/**
 * 작업실 출퇴근 도장기 v1
 * - 아이폰 단축어(와이파이 연결/해제)와 웹 작업실(온라인 출근)이 이 주소로 도장을 보냄
 * - 구글 시트 '기록' 탭에 한 줄씩 쌓이고, '요약' 탭에 그래프가 그려짐
 */

// ▼▼▼ 여기만 바꾸세요 ▼▼▼
const SECRET = '여기에-나만의-비밀번호';   // 영문/숫자로. 남이 도장 못 찍게 막는 열쇠
// ▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲▲

const TZ = 'Asia/Seoul';
const LOG = '기록';
const SUMMARY = '요약';
const BOUNCE_MIN = 10; // 퇴근 후 10분 안에 다시 출근하면(와이파이 잠깐 끊김) 같은 출근으로 이어붙임
const HEADERS = ['날짜', '출근', '퇴근', '장소', '작업시간(분)', '메모'];
const PLACES = { studio: '작업실', online: '온라인' };

// ───────── 주소로 들어오는 도장 ─────────
function doGet(e) {
  return handle_((e && e.parameter) || {});
}

function doPost(e) {
  let p = (e && e.parameter) || {};
  if (e && e.postData && e.postData.contents) {
    try { p = Object.assign({}, p, JSON.parse(e.postData.contents)); } catch (err) { /* 폼 형식이면 무시 */ }
  }
  return handle_(p);
}

function handle_(p) {
  if (p.key !== SECRET) return reply_('🔒 비밀번호가 틀렸어요');
  const place = PLACES[p.place] || PLACES.studio;

  const lock = LockService.getScriptLock();
  lock.waitLock(10000);
  try {
    const sh = logSheet_();
    const now = new Date();
    if (p.type === 'in') return reply_(checkIn_(sh, place, now));
    if (p.type === 'out') return reply_(checkOut_(sh, place, now));
    return reply_('type은 in 또는 out 이어야 해요');
  } finally {
    lock.releaseLock();
  }
}

// ───────── 출근 ─────────
function checkIn_(sh, place, now) {
  const rows = readRows_(sh);

  // 이미 출근 중인 기록이 있나?
  const open = lastOpen_(rows, place);
  if (open) {
    if (sameDay_(open.inAt, now)) {
      return '😊 이미 ' + place + ' 출근 중이에요 (' + hm_(open.inAt) + '부터)';
    }
    sh.getRange(open.r, 6).setValue('퇴근 미기록'); // 지난날 퇴근 도장을 못 찍은 경우
  }

  // 방금 퇴근했다가 다시 들어온 경우 → 이어붙이기
  const last = lastOf_(rows, place);
  if (last && last.outAt instanceof Date && sameDay_(last.outAt, now) &&
      now - last.outAt < BOUNCE_MIN * 60000) {
    sh.getRange(last.r, 3).setValue('');
    sh.getRange(last.r, 5).setValue('');
    return '🔁 다시 오셨네요! ' + hm_(last.inAt) + ' 출근에 이어서 기록할게요';
  }

  sh.appendRow([ymd_(now), now, '', place, '', '']); // 날짜는 글자로 넣으면 시트가 날짜로 인식
  return (place === PLACES.online ? '💻 ' : '🏠 ') + place + ' 출근 도장 쾅! ' + hm_(now);
}

// ───────── 퇴근 ─────────
function checkOut_(sh, place, now) {
  const rows = readRows_(sh);
  const open = lastOpen_(rows, place);
  if (!open) return '🤔 ' + place + ' 출근 기록이 없어서 퇴근 도장은 건너뛰었어요';

  if (!sameDay_(open.inAt, now)) {
    sh.getRange(open.r, 6).setValue('퇴근 미기록');
    return '⚠️ 지난 출근(' + ymd_(open.inAt) + ')의 퇴근 도장이 빠져 있었어요. 시트에서 직접 고쳐주세요';
  }

  const mins = Math.round((now - open.inAt) / 60000);
  sh.getRange(open.r, 3).setValue(now);
  sh.getRange(open.r, 5).setValue(mins);
  return '👋 퇴근 도장 쾅! 오늘 ' + place + '에서 ' + Math.floor(mins / 60) + '시간 ' + (mins % 60) + '분 작업했어요';
}

// ───────── 도우미 ─────────
function readRows_(sh) {
  const n = sh.getLastRow() - 1;
  if (n < 1) return [];
  return sh.getRange(2, 1, n, 4).getValues().map(function (v, i) {
    return { r: i + 2, inAt: v[1], outAt: v[2], place: v[3] };
  });
}

function lastOf_(rows, place) {
  for (let i = rows.length - 1; i >= 0; i--) {
    if (rows[i].place === place && rows[i].inAt instanceof Date) return rows[i];
  }
  return null;
}

function lastOpen_(rows, place) {
  const last = lastOf_(rows, place);
  return last && !(last.outAt instanceof Date) ? last : null;
}

function logSheet_() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  let sh = ss.getSheetByName(LOG);
  if (!sh) {
    sh = ss.insertSheet(LOG, 0);
    sh.appendRow(HEADERS);
    sh.setFrozenRows(1);
    sh.getRange('A:A').setNumberFormat('yyyy-mm-dd');
    sh.getRange('B:C').setNumberFormat('HH:mm');
    sh.getRange('E:E').setNumberFormat('0');
    sh.getRange(1, 1, 1, HEADERS.length).setFontWeight('bold');
  }
  return sh;
}

function ymd_(d) { return Utilities.formatDate(d, TZ, 'yyyy-MM-dd'); }
function hm_(d) { return Utilities.formatDate(d, TZ, 'HH:mm'); }
function sameDay_(a, b) { return a instanceof Date && b instanceof Date && ymd_(a) === ymd_(b); }
function reply_(msg) { return ContentService.createTextOutput(msg).setMimeType(ContentService.MimeType.TEXT); }

// ───────── 처음 한 번만 실행: 시트·요약·그래프 만들기 ─────────
function setup() {
  const ss = SpreadsheetApp.getActiveSpreadsheet();
  ss.setSpreadsheetTimeZone(TZ);
  logSheet_();

  let sum = ss.getSheetByName(SUMMARY);
  if (!sum) sum = ss.insertSheet(SUMMARY);
  sum.clear();

  // 날짜별 · 장소별 작업시간(분)
  sum.getRange('A1').setFormula(
    '=IFERROR(QUERY(' + LOG + '!A1:E, "select A, sum(E) where A is not null and E is not null ' +
    'group by A pivot D label A \'날짜\'", 1), "아직 기록이 없어요")');
  sum.getRange('A:A').setNumberFormat('yyyy-mm-dd');

  // 이번 달 요약
  sum.getRange('E1').setValue('이번 달').setFontWeight('bold');
  sum.getRange('E2').setValue('출근한 날');
  sum.getRange('F2').setFormula(
    '=IFERROR(COUNTUNIQUE(FILTER(' + LOG + '!A2:A, TEXT(' + LOG + '!A2:A,"yyyy-mm")=TEXT(TODAY(),"yyyy-mm"))), 0)');
  sum.getRange('E3').setValue('작업실 출근한 날');
  sum.getRange('F3').setFormula(
    '=IFERROR(COUNTUNIQUE(FILTER(' + LOG + '!A2:A, TEXT(' + LOG + '!A2:A,"yyyy-mm")=TEXT(TODAY(),"yyyy-mm"), ' +
    LOG + '!D2:D="작업실")), 0)');
  sum.getRange('E4').setValue('총 작업시간(시간)');
  sum.getRange('F4').setFormula(
    '=ROUND(SUMIFS(' + LOG + '!E2:E, ' + LOG + '!A2:A, ">="&(EOMONTH(TODAY(),-1)+1), ' +
    LOG + '!A2:A, "<="&EOMONTH(TODAY(),0))/60, 1)');

  // 하루 작업시간 그래프 (장소별로 쌓인 막대)
  sum.getCharts().forEach(function (c) { sum.removeChart(c); });
  sum.insertChart(
    sum.newChart()
      .asColumnChart()
      .addRange(sum.getRange('A1:C400'))
      .setStacked()
      .setOption('title', '하루 작업시간 (분)')
      .setPosition(6, 5, 0, 0)
      .build());

  SpreadsheetApp.flush();
}

// ───────── 편집기에서 눌러보는 테스트 ─────────
function testStamp() {
  Logger.log(handle_({ key: SECRET, type: 'in', place: 'studio' }).getContent());
  Logger.log(handle_({ key: SECRET, type: 'out', place: 'studio' }).getContent());
}

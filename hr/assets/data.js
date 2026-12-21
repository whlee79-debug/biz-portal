/* 인사·총무 대시보드 데이터 — 자동 생성(tools/build_hr.py), 모든 수치는 가상 데모 데이터 */
const DATA = {
  asOf: "2026년 11월",
  months: ["2026-01", "2026-02", "2026-03", "2026-04", "2026-05", "2026-06", "2026-07", "2026-08", "2026-09", "2026-10", "2026-11"],
  monthLabels: ["1월", "2월", "3월", "4월", "5월", "6월", "7월", "8월", "9월", "10월", "11월"],
  people: {
    headcount: [112, 114, 116, 117, 116, 117, 117, 117, 119, 120, 120],
    laborCost: [488, 500, 528, 540, 521, 508, 504, 492, 527, 541, 536], // 정직원 인건비(생산직 노무비 + 사무직, 잔업·특근 포함 · 파견 별도)
    joins: [2, 3, 4, 2, 1, 2, 1, 2, 3, 2, 2],
    leaves: [1, 1, 2, 1, 2, 1, 1, 2, 1, 1, 2],
    notes: ["충전·포장 오퍼레이터 2명 입사", "", "성수기 대비 충전·포장 4명 입사 · 3/18 포장라인 산재 1건", "", "계약 만료 퇴사 2명(충전·포장)", "", "", "", "해외영업 1명(9/1) 외 2명 입사", "충전·포장 2명 입사 · 제조 기사 채용 진행 중", "충전·포장 1명(11/17)·제조 기사 1명(11/24) 입사 · 퇴사 2명"],
    attritionPct: 12.8
  },
  shift: {
    prodStaff: [67, 69, 70, 71, 70, 70, 70, 70, 71, 72, 72], // 생산직(정직원)
    officeStaff: [45, 45, 46, 46, 46, 47, 47, 47, 48, 48, 48], // 사무직(연구·영업·구매·경영지원)
    dispatchStaff: [18, 20, 32, 36, 30, 22, 18, 14, 26, 30, 28], // 파견직 평균 인원
    dispatchManDays: [378, 400, 672, 756, 630, 462, 378, 280, 546, 630, 588], // 파견 공수(연인원)
    overtimeHours: [1200, 1350, 2100, 2350, 1900, 1500, 1400, 1050, 1950, 2300, 2150], // 잔업 시간(생산직 합계)
    holidayHours: [240, 300, 520, 610, 450, 320, 280, 160, 480, 580, 530], // 특근(휴일근로) 시간
    allowance: [36, 41, 66, 74, 59, 46, 42, 30, 61, 72, 67], // 잔업·특근 수당(백만 원)
    dispatchCost: [51, 54, 91, 102, 85, 62, 51, 38, 74, 85, 79] // 파견용역비(백만 원)
  },
  safety: {
    noAccidentDays: [181, 209, 13, 43, 74, 104, 135, 166, 196, 227, 257], // 무재해 일수(월말 누적)
    accidents: [0, 0, 1, 0, 0, 0, 0, 0, 0, 0, 0],       // 산업재해 건수
    nearMiss: [4, 3, 6, 5, 4, 3, 3, 2, 5, 6, 5]         // 아차사고 신고 건수
  },
  departments: [
    { name: "제조팀", count: 14, cost: 65, note: "벌크 제조·칭량·유화 — CGMP 제조실 2교대" },
    { name: "충전·포장팀", count: 38, cost: 162, note: "충전 라인 6개·포장 — 성수기 파견 인력 운영" },
    { name: "품질관리팀", count: 12, cost: 53, note: "QC 시험(미생물·이화학)·QA·CGMP 문서 관리" },
    { name: "물류팀", count: 8, cost: 36, note: "원부자재 입고·완제품 출하·창고 관리" },
    { name: "연구소", count: 18, cost: 86, note: "처방 개발·안정성 시험·기능성 심사" },
    { name: "영업·마케팅", count: 12, cost: 56, note: "국내·해외 ODM 고객사 영업, 샘플 대응" },
    { name: "구매·생산관리", count: 8, cost: 34, note: "원부자재 구매·생산계획(MRP)" },
    { name: "경영지원", count: 10, cost: 44, note: "인사·회계·총무·IT·안전보건" }
  ],
  decisions: [
    { title: "2027 상반기 선케어 성수기 인력 운영안", desc: "파견 최대 40명 vs 계약직 직접고용 20명 — 파견 2년 한도·비용 비교", due: "1/8" },
    { title: "2027년 임금 인상률·인건비 예산 확정", desc: "3% 인상 시 연간 총부담 약 1.7억 증가 — 정직원 120명 기준", due: "1/15" }
  ],
  recruiting: {
    stages: ["1. 신규 지원자 수신", "2. 서류 합격(면접 대기)", "3. 면접 진행", "4. 오퍼 제안", "5. 최종 합격", "6. 불합격"],
    candidates: [
      { name: "임채원", position: "충전·포장 오퍼레이터", stage: "1. 신규 지원자 수신", applied: "2026-12-15", channel: "워크넷", rating: "", interview: "", memo: "화장품 포장라인 1년 — 2교대 가능" },
      { name: "조민서", position: "화장품 제조 기사(벌크)", stage: "2. 서류 합격(면접 대기)", applied: "2026-12-07", channel: "채용사이트", rating: "", interview: "2026-12-29 10:30", memo: "크림 유화 공정 3년 — 12/29 면접 예정" },
      { name: "이서연", position: "QC 연구원(미생물·이화학)", stage: "3. 면접 진행", applied: "2026-10-15", channel: "채용사이트", rating: "", interview: "2026-12-23 10:30", memo: "미생물 한도시험·HPLC 3년 — 12/23 2차(임원) 면접 예정" },
      { name: "오세훈", position: "화장품 제조 기사(벌크)", stage: "3. 면접 진행", applied: "2026-10-28", channel: "채용사이트", rating: "", interview: "2026-12-22 14:00", memo: "화장품 OEM 벌크 제조 4년 — 12/22 유화 실기 평가 예정" },
      { name: "김민준", position: "처방개발 연구원(스킨케어)", stage: "4. 오퍼 제안", applied: "2026-10-02", channel: "헤드헌터", rating: "A (적극 추천)", interview: "2026-12-08 14:00", memo: "선케어·크림 제형 6년 — 1/11 입사 목표, 처우 협의 중" },
      { name: "윤하린", position: "충전·포장 오퍼레이터", stage: "4. 오퍼 제안", applied: "2026-11-02", channel: "워크넷", rating: "B (추천)", interview: "2026-12-10 15:00", memo: "1/5 입사 목표 (주간조)" },
      { name: "최수아", position: "해외영업(북미)", stage: "5. 최종 합격", applied: "2026-07-02", channel: "헤드헌터", rating: "A (적극 추천)", interview: "2026-07-24 14:00", memo: "9/1 입사 완료 — 북미 ODM 계약 담당" },
      { name: "정다은", position: "충전·포장 오퍼레이터", stage: "5. 최종 합격", applied: "2026-09-05", channel: "사내 추천", rating: "A (적극 추천)", interview: "2026-09-15 10:00", memo: "10/6 입사 완료" },
      { name: "강지우", position: "화장품 제조 기사(벌크)", stage: "5. 최종 합격", applied: "2026-10-10", channel: "사내 추천", rating: "A (적극 추천)", interview: "2026-11-04 16:00", memo: "11/24 입사 완료" },
      { name: "박지훈", position: "충전·포장 오퍼레이터", stage: "5. 최종 합격", applied: "2026-10-20", channel: "워크넷", rating: "B (추천)", interview: "2026-10-27 15:00", memo: "11/17 입사 완료 (주간조)" },
      { name: "한도현", position: "화장품 제조 기사(벌크)", stage: "6. 불합격", applied: "2026-09-12", channel: "채용사이트", rating: "D (비추천)", interview: "", memo: "CGMP 제조실 경험 없음" }
    ],
    positions: [
      { name: "화장품 제조 기사(벌크)", dept: "제조팀", type: "정규직", count: 2, opened: "2026-08-01", target: "2027-01-29", status: "진행중" },
      { name: "QC 연구원(미생물·이화학)", dept: "품질관리팀", type: "정규직", count: 1, opened: "2026-08-18", target: "2027-01-15", status: "진행중" },
      { name: "처방개발 연구원(스킨케어)", dept: "연구소", type: "정규직", count: 1, opened: "2026-09-01", target: "2027-01-15", status: "진행중" },
      { name: "충전·포장 오퍼레이터", dept: "충전·포장팀", type: "계약직", count: 4, opened: "2026-09-01", target: "2027-01-29", status: "진행중" },
      { name: "해외영업(북미)", dept: "영업·마케팅", type: "정규직", count: 1, opened: "2026-06-15", target: "2026-08-31", status: "마감" }
    ],
    channels: [
      { name: "채용사이트", applied: 221, screened: 68, interviewed: 29, offered: 12, hired: 10, spend: 1550, costPerHire: 155, daysToHire: 32, note: "사람인·잡코리아 공고비 — 생산·연구직 주력" },
      { name: "워크넷", applied: 128, screened: 43, interviewed: 17, offered: 8, hired: 7, spend: 0, costPerHire: 0, daysToHire: 28, note: "공공 무료 채널 — 충전·포장 오퍼레이터에 유효" },
      { name: "사내 추천", applied: 20, screened: 13, interviewed: 9, offered: 5, hired: 5, spend: 500, costPerHire: 100, daysToHire: 21, note: "추천 포상금 100만 원/명 — 정착률 가장 높음" },
      { name: "헤드헌터", applied: 10, screened: 7, interviewed: 4, offered: 1, hired: 1, spend: 1100, costPerHire: 1100, daysToHire: 55, note: "해외영업·연구직 — 연봉 20~25% 수수료" },
      { name: "직접 지원", applied: 27, screened: 6, interviewed: 2, offered: 1, hired: 1, spend: 0, costPerHire: 0, daysToHire: 35, note: "홈페이지·화장품 업계 커뮤니티" }
    ]
  }
};

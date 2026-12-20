/**
 * ═══════════════════════════════════════════════════
 *  Domestic (Korean) papers — journals and conferences such as HCLT
 *  Shown under the "Domestic" tab of the Publications page, in the same
 *  format as the international list but without the figure, and with
 *  every lab member bolded (via `name` / `name_ko` in data/members.js).
 *  The tab appears only once this list has at least one paper.
 *
 *  HOW TO ADD A PAPER:
 *  Same fields as data/publications.js — copy an entry and edit it.
 *  Papers are grouped by year and sorted newest-first automatically.
 *
 *  Fields:
 *    title    — Title as published (Korean is fine)
 *    authors  — Author list, comma-separated; the PI and lab members
 *               are bolded automatically
 *    venue    — Venue name ending in the year, e.g.
 *               'Annual Conference on Human and Language Technology (HCLT), 2026'
 *               The short badge ('HCLT 2026') is derived from it.
 *    year     — Publication year (number)
 *    type     — "conf" | "journal"
 *    award    — (optional) Prize this paper won, e.g. 'Outstanding Research Presentation Award'.
 *               `award_ko` is the Korean label. Shown as a badge next to the
 *               venue tag; leave both out when there is no prize.
 *    links    — Array of { label, url }
 *    tags     — Array of keyword hashtags
 * ═══════════════════════════════════════════════════
 */
const DOMESTIC_PUBLICATIONS = [

  // ──────────── 2026 ────────────
  {
    title: '대규모 추론 모델의 선택적 조기 종료를 위한 추론 경계 최적화',
    authors: '서채영, 김예찬',
    venue: 'Annual Conference on Human and Language Technology (HCLT), 2026',
    year: 2026,
    type: 'conf',
    links: [],
    tags: ['Large Reasoning Models', 'Early Exit', 'Inference Efficiency'],
  },
  {
    title: '거대 언어 모델의 효율적 미세조정을 위한 계층 적응형 그룹 공유 적응',
    authors: '김진희, 조은영, 김예찬',
    venue: 'Annual Conference on Human and Language Technology (HCLT), 2026',
    year: 2026,
    type: 'conf',
    links: [],
    tags: ['LLM', 'Parameter-Efficient Fine-Tuning', 'Parameter Sharing'],
  },
  {
    title: '블록 좌표 하강법 기반 파인튜닝을 위한 민감도 인지 샘플링 예산 조정',
    authors: '조은영, 김진희, 김예찬',
    venue: 'Annual Conference on Human and Language Technology (HCLT), 2026',
    year: 2026,
    type: 'conf',
    award: 'Outstanding Research Presentation Award',
    award_ko: '우수논문 발표상',
    links: [],
    tags: ['Block-Coordinate Training', 'Fine-Tuning', 'Sensitivity'],
  },
];

/**
 * ═══════════════════════════════════════════════════
 *  Research areas (shown on the Research page)
 *
 *  HOW TO ADD A NEW RESEARCH AREA:
 *  Add an object to the array. `id` must match the
 *  `area` field used in data/publications.js, so the
 *  page can pull that area's papers automatically.
 *
 *  Fields:
 *    id          — Area key
 *    title       — Area title
 *    description — Overview paragraph (EN), description_ko for KO
 *    keywords    — Array of keyword strings, listed as "Topics" under
 *                  the overview
 *    figure      — Static SVG drawn for this area (images/research/),
 *                  shown beside the overview like a paper figure
 *    caption     — One-sentence figure caption (EN), caption_ko for KO
 *
 *  Papers are not listed here; the Publications page has them all.
 * ═══════════════════════════════════════════════════
 */
const RESEARCH = [
  {
    id: 'ai4science',
    title: 'AI for Science',
    description: 'Science has its own languages: SMILES strings, reaction descriptions, decades of materials literature. We build language models that read them and connect that text to molecular structure and physical properties. Our work covers chemical language representation learning for molecular property prediction, cross-modal alignment between molecules and the text that describes them, and adapting general-purpose language models to materials science through domain-aware continued pre-training and knowledge transfer.',
    description_ko: '과학에는 고유한 언어가 있습니다. SMILES 문자열, 반응 기술문, 수십 년간 축적된 재료 문헌이 그것입니다. 우리는 이러한 언어를 읽고 분자 구조 및 물성과 연결하는 언어 모델을 연구합니다. 분자 물성 예측을 위한 화학 언어 표현 학습, 분자와 이를 설명하는 텍스트 간의 교차 모달 정렬, 그리고 도메인 특화 추가 사전학습과 지식 전이를 통한 범용 언어 모델의 재료과학 적응을 다룹니다.',
    keywords: ['Molecular Property Prediction', 'Chemical Language Models', 'Materials Science NLP', 'Domain Adaptation'],
    figure: 'images/research/ai4science.svg',
    caption: 'Molecules, crystals, and proteins all have a written form, such as SMILES strings, formulas, and amino-acid sequences, so one language model can read them and predict properties, propose candidates, and answer questions.',
    caption_ko: '분자, 결정, 단백질은 SMILES 문자열, 화학식, 아미노산 서열처럼 모두 글로 쓰인 형태를 가지므로, 하나의 언어 모델이 이를 읽고 물성을 예측하고, 후보 물질을 제안하고, 질문에 답할 수 있습니다.',
  },
  {
    id: 'efficient',
    title: 'Efficient AI',
    description: 'Large models are limited less by ideas than by memory and compute. We look for the parts of a computation that actually carry signal and cut the rest. On the training side this means memory-efficient fine-tuning: deciding which blocks to update and how gradients should reach them, letting the forward pass tell the backward pass where to spend memory, and adapting a large model through a small guided proxy. On the inference side we sparsify information flows, route tokens dynamically so easy inputs take short paths, and prune model structure. We also study data efficiency through active learning and core-set selection.',
    description_ko: '대규모 모델의 한계는 아이디어보다 메모리와 연산에서 옵니다. 우리는 연산 중 실제로 의미 있는 부분을 찾아내고 나머지를 줄입니다. 학습 측면에서는 어떤 블록을 갱신하고 그래디언트를 어떻게 전달할지 결정하는 방법, 순전파가 역전파의 메모리 사용처를 알려주는 방법, 작은 프록시로 큰 모델을 적응시키는 방법 등 메모리 효율적 미세조정을 연구합니다. 추론 측면에서는 정보 흐름을 희소화하고, 쉬운 입력이 짧은 경로를 지나도록 토큰을 동적으로 라우팅하며, 모델 구조를 가지치기합니다. 능동 학습과 코어셋 선택을 통한 데이터 효율성도 함께 다룹니다.',
    keywords: ['Memory-Efficient Training', 'Optimizer Design', 'Sparse Transformers',
               'Dynamic Token Routing', 'KV Cache Compression', 'Model Compression', 'Active Learning'],
    figure: 'images/research/efficient.svg',
    caption: 'Compression keeps what a model needs and drops the rest: fewer neurons and connections, and weights that are mostly zero and stored in a few bits.',
    caption_ko: '압축은 모델에 필요한 것만 남기고 나머지를 덜어냅니다. 뉴런과 연결은 줄고, 가중치는 대부분 0이 되며 적은 비트로 저장됩니다.',
  },
  {
    id: 'nlp',
    title: 'Reliable & Robust AI',
    description: 'A model that scores well on a benchmark often leans on shortcuts in the data, and fine-tuning on imperfect labels makes that worse. We study how to keep models dependable when the data does not cooperate: mitigating dataset bias during parameter-efficient fine-tuning, keeping that fine-tuning robust and generalizable under noisy labels, and stabilizing training with adversarial and virtual-adversarial objectives. We also work on representation learning for words and subwords a model has never seen.',
    description_ko: '벤치마크 점수가 높은 모델도 데이터의 지름길에 기대는 경우가 많고, 불완전한 레이블로 미세조정하면 문제는 더 커집니다. 우리는 데이터가 이상적이지 않은 상황에서도 모델을 신뢰할 수 있게 만드는 방법을 연구합니다. 파라미터 효율적 미세조정 과정에서의 데이터셋 편향 완화, 잡음 레이블 하에서의 강건하고 일반화되는 미세조정, 적대적·가상 적대적 목적함수를 통한 학습 안정화를 다룹니다. 모델이 학습 중 본 적 없는 단어와 서브워드에 대한 표현 학습도 함께 연구합니다.',
    keywords: ['Bias Mitigation', 'Noisy Label Learning', 'Adversarial Training', 'Parameter-Efficient Fine-Tuning', 'Representation Learning'],
    figure: 'images/research/reliable.svg',
    caption: 'A brittle model sits in a sharp minimum, so a small change such as a typo sends its loss up and flips the prediction. A robust model sits in a flat minimum, and the same nudge barely moves it.',
    caption_ko: '취약한 모델은 뾰족한 최소점에 있어 오타 같은 작은 변화에도 손실이 크게 올라 예측이 뒤집힙니다. 강건한 모델은 평평한 최소점에 있어 같은 변화에도 거의 흔들리지 않습니다.',
  },
  {
    id: 'safety',
    title: 'AI Safety',
    description: 'As language models reach more people and are given more autonomy, being accurate on average is not enough; they also have to fail safely. We study how to keep a model\'s behavior within the bounds intended for it: aligning models with human preferences without giving up helpfulness, making safeguards hold against adversarial and jailbreak prompts, and detecting when a model is likely to hallucinate or be confidently wrong. This direction grows out of our work on robustness, where dataset bias and adversarial inputs are already treated as things a model must withstand.',
    description_ko: '언어 모델이 더 많은 사람에게 쓰이고 더 많은 자율성을 갖게 되면서, 평균적으로 정확한 것만으로는 충분하지 않습니다. 실패하더라도 안전하게 실패해야 합니다. 우리는 모델의 행동을 의도된 범위 안에 유지하는 방법을 연구합니다. 유용성을 잃지 않으면서 인간의 선호에 맞춰 모델을 정렬하는 방법, 적대적 프롬프트와 탈옥(jailbreak) 시도에도 안전장치가 유지되도록 하는 방법, 그리고 모델이 환각을 일으키거나 확신을 갖고 틀릴 가능성을 탐지하는 방법을 다룹니다. 이 방향은 데이터셋 편향과 적대적 입력을 모델이 견뎌야 할 대상으로 다뤄 온 강건성 연구에서 이어집니다.',
    keywords: ['Alignment', 'Jailbreak Robustness', 'Hallucination Detection', 'Uncertainty Calibration', 'Red Teaming'],
    figure: 'images/research/safety.svg',
    caption: 'Safety alignment works like a shield: jailbreak prompts, from role-play framings to adversarial suffixes, are turned away, while ordinary requests pass through and get a helpful answer.',
    caption_ko: '안전 정렬은 방패처럼 작동합니다. 역할극 형식부터 적대적 접미어까지 다양한 탈옥 프롬프트는 막아내고, 일반적인 요청은 그대로 통과해 도움이 되는 답을 받습니다.',
  },
  {
    id: 'agent',
    title: 'Language Agents',
    description: 'A language model becomes an agent when it stops answering a single question and starts working toward a goal: planning over several steps, calling tools, reading what comes back, and deciding what to do next. We study how to make such agents capable and affordable at once: reasoning that spends compute only on the steps that need it, tool use that stays reliable over long interactions, and agents built for specialized domains where the data and the requirements are particular. One current example is an AI agent for basketball game analysis, developed with the Korea Basketball Association.',
    description_ko: '언어 모델이 하나의 질문에 답하는 것을 넘어 목표를 향해 일하기 시작하면 에이전트가 됩니다. 여러 단계를 계획하고, 도구를 호출하고, 돌아온 결과를 읽고, 다음에 무엇을 할지 결정합니다. 우리는 이러한 에이전트를 유능하면서도 감당할 수 있는 비용으로 만드는 방법을 연구합니다. 꼭 필요한 단계에만 연산을 쓰는 추론, 긴 상호작용에서도 안정적으로 유지되는 도구 사용, 그리고 데이터와 요구 사항이 특수한 전문 도메인을 위한 에이전트를 다룹니다. 대한민국농구협회와 함께 개발 중인 농구 경기 분석 AI 에이전트가 그 한 예입니다.',
    keywords: ['LLM Agents', 'Tool Use', 'Planning', 'Efficient Reasoning', 'Domain-specific Agents'],
    figure: 'images/research/agent.svg',
    caption: 'An agent works toward a goal step by step: it plans, acts by using a tool (search, code, files), observes the result, and plans the next move.',
    caption_ko: '에이전트는 목표를 향해 한 단계씩 나아갑니다. 계획하고, 검색·코드·파일 같은 도구로 행동하고, 결과를 관찰한 뒤, 다음 움직임을 계획합니다.',
  },
];

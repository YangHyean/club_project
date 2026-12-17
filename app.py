# 학교 답지 유출 사건 추리 게임
# Streamlit 웹 배포용

from pathlib import Path
import streamlit as st

# -----------------------------
# 기본 설정 및 이미지 경로
# -----------------------------
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR

CHAR_IMAGES = {
    "전교 1등": IMAGE_DIR / "1000016946.jpeg",
    "전교 꼴등": IMAGE_DIR / "1000016945.jpeg",
    "경비원": IMAGE_DIR / "1000016944.jpeg",
    "평범한 학생": IMAGE_DIR / "1.png",
    "담임선생님": IMAGE_DIR / "2.png",
}

SCHOOL_IMAGE = IMAGE_DIR / "다운로드.png"


def image_or_none(path):
    return str(path) if path.exists() else None


# -----------------------------
# 게임 데이터
# -----------------------------
ALIBIS = {
    "담임선생님": [
        "저는 오후 6시쯤 퇴근해서 집에 갔었는데, 내일 제출해야 할 중요한 서류를 교무실 서랍에 두고 온 게 생각났습니다.",
        "그래서 한 7시 쯤? 저녁에 다시 학교로 돌아와 교무실 문을 열고 서류만 챙겨서 바로 나왔습니다.",
        "그때 교무실에 시험 답지가 있었는지는 잘 모르겠습니다."
    ],
    "전교 꼴등": [
        "아, 진짜 저 아니에요!",
        "저는 오늘 학교 끝나자마자 바로 PC방으로 갔어요.",
        "오후 5시부터 7시까지 계속 PC방에서 게임만 하고 있었습니다.",
        "PC방 CCTV 기록이랑 결제 내역도 다 있다고요!",
        "나갈 때 PC방에 들어오는 평범한 학생이랑 눈이 마주쳤어요.",
        "그리고 학교를 지나쳐 집에 가는데 학교 안에서 바람을 쐬고 있는 전교 1등을 봤어요."
    ],
    "전교 1등": [
        "야간 자율 학습 중에 머리가 너무 답답해서 잠깐 쉬었어요.",
        "그때는 교무실 근처에는 가지 않았고, 전교 꼴등이랑은 쉬러 나왔을 때 잠깐 만났어요.",
        "제가 시험 답지를 빼돌렸다는 건 말도 안 되는 이야기예요.\n\n저는 전교 1등인걸요? 제가 전교 1등을 놓일 이유가 뭐가 있어요!!"
    ],
    "평범한 학생": [
        "저는 오후 7시에 PC방에 가서 한 시간 정도 게임했어요.",
        "그리고 바로 집에 갔어요.",
        "정말이에요. 저희 엄마한테 물어봐도 돼요!"
    ],
    "경비원": [
        "저는 아침부터 계속 학교 정문이랑 순찰로를 지키고 있었죠.",
        "저녁에는 7시에 학교를 한 바퀴 순찰하고 경비실로 돌아왔어요.",
        "그 뒤에 잠깐 잠이 들었는데...",
        "제가 잠들지만 않았어도 더 빨리 알아챘을 텐데 말이죠."
    ]
}


HINTS = {
    "1": {
        "title": "PC방 영수증",
        "question": "[국어] '국물'이 [궁물]로 발음되는 것처럼, ㄱ, ㄷ, ㅂ, ㄹ 등이 ㄴ, ㅁ, ㅇ을 만나 닮아가는 음운 변동 현상은?",
        "options": [
            "1) 구개음화",
            "2) 비음화",
            "3) 두음법칙",
            "4) 유음화"
        ],
        "num_ans": "2",
        "text_ans": "비음화",
        "evidence": (
            "📌 **PC방 영수증**\n\n"
            "전교 꼴등은 오후 5시부터 7시까지 PC방에 있었던 기록이 확인되었다.\n\n"
            "평범한 학생은 오후 7시부터 8시까지 PC방에 있었던 기록이 확인되었다.\n\n"
            "전교 꼴등의 PC방 이용이 끝나는 시각과 평범한 학생이 PC방에 입장한 시각이 동일하다."
        )
    },

    "2": {
        "title": "학교 CCTV",
        "question": "[과학] 물질을 구성하는 기본 입자인 원자에서 원자핵 주위를 돌고 있는 입자는?",
        "options": [
            "1) 양성자",
            "2) 중성자",
            "3) 전자",
            "4) 쿼크"
        ],
        "num_ans": "3",
        "text_ans": "전자",
        "evidence": (
            "📌 **학교 CCTV**\n\n"
            "전교 1등이 야간 자율 학습 중 종이를 들고 "
            "약 20분 동안 학교 밖으로 나갔다가 다시 돌아온 모습이 확인되었다."
        )
    },

    "3": {
        "title": "경비실 CCTV",
        "question": "[역사] 시험을 치러 관리를 선발하는 과거제를 처음 도입한 국가는?",
        "options": [
            "1) 발해",
            "2) 통일 신라",
            "3) 조선",
            "4) 고려"
        ],
        "num_ans": "4",
        "text_ans": "고려",
        "evidence": (
            "📌 **경비실 CCTV**\n\n"
            "경비원이 저녁 시간에 학교 주변을 1번 순찰한 뒤 "
            "손에 종이를 들고 경비실로 돌아가는 모습이 확인되었고 "
            "이후 다시 경비실에서 나오지 않은 것을 알 수 있다."
        )
    },

    "4": {
        "title": "학생들의 증언",
        "question": "[사회] 독일 바이마르 헌법에서 세계 최초로 보장된 기본권은?",
        "options": [
            "1) 자유권",
            "2) 평등권",
            "3) 사회권",
            "4) 청구권"
        ],
        "num_ans": "3",
        "text_ans": "사회권",
        "evidence": (
            "📌 **학생들의 증언**\n\n"
            "담임 선생님이 퇴근하셨다가 두고 온 물건 때문에 "
            "다시 학교로 돌아오는 것을 봤다는 증언이 확보되었다.\n\n"
            "담임 선생님은 금방 무언가를 들고 다시 집으로 돌아갔다고 한다."
        )
    }
}


CORRECT_ANSWER = "전교 1등"


FINAL_STORY = """
# 📖 사건의 진실

---

## 📖 사건의 배경

부잣집 도련님인 전교 1등은 어릴 때부터 가문의 가업을 물려받을 후계자로 길러졌다.

가업을 물려받기 위해서는 뛰어난 능력을 증명해야 했고, 그중에서도 학업 성적은 중요한 평가 기준이었다.

전교 1등은 가문의 기대에 부응하기 위해 누구보다 열심히 공부했고, 마침내 전교 1등이라는 자리를 굳건히 지켜냈다.

## 📖 사건의 시작

하지만 시험을 2주 앞둔 어느 날, 갑작스럽게 가문의 가업이 경영난으로 무너지게 되었다.

평생 가업을 물려받기 위해 공부해 왔던 전교 1등에게는 더 이상 공부를 열심히 해야 할 이유가 사라진 것이나 다름없었다.

자신이 그토록 노력해 온 이유와 목표를 잃어버린 전교 1등은 큰 허무함을 느꼈고, 결국 공부를 포기하게 되었다.

## 📖 수상한 제안

그러던 중, 전교 1등은 평소 좋아하던 전교 꼴등이 과거에 했던 말을 떠올렸다.

꼴등은 늘 자신을 낮게 평가하고, 성적이 나쁘다는 이유만으로 실망의 눈빛을 보내던 선생님들에게 보란 듯이 달라진 모습을 보여주고 싶어 했다.

그 진심을 알고 있기에, 전교 1등은 그를 행복하게 만들어주고 싶었다.

어차피 자신은 더 이상 잃을 것이 없었기에, 마침내 전교 꼴등에게 한 가지 제안을 건넸다.

> "내가 시험 답지를 구해 줄 테니까, 아무한테도 말하지 말고 혼자 받아서 1등 해."

전교 꼴등은 자신이 그토록 원하던 기회가 찾아왔다고 생각했다.

결국 전교 1등의 말을 믿고 답지를 받기로 했다.

## 🔎 사건의 진실

전교 1등은 가업이 무너진 뒤 삶의 목표를 잃고 공부를 포기했다.

이후 시험 답지를 빼돌려 전교 꼴등에게 답지를 주겠다고 제안했다.

전교 꼴등은 자신을 무시했던 선생님들에게 인정받고 싶다는 마음에 전교 1등의 제안을 받아들였다.

그리고 아무에게도 말하지 않은 채 답지를 받아 1등을 하려고 했다.

하지만 모든 증거와 알리바이를 종합한 결과,

**시험 답지를 빼돌린 진짜 범인은 전교 꼴등이 아닌 전교 1등이었다.**
"""


# -----------------------------
# Streamlit 페이지 설정
# -----------------------------
st.set_page_config(
    page_title="학교 답지 유출 사건",
    page_icon="🔍",
    layout="wide"
)


# -----------------------------
# 화면 디자인
# -----------------------------
st.markdown(
    """
    <style>
    .stApp {
        font-size: 19px;
    }

    [data-testid="stMarkdownContainer"] p,
    [data-testid="stMarkdownContainer"] li {
        font-size: 19px;
        line-height: 1.8;
    }

    h1 {
        font-size: 36px !important;
    }

    h2 {
        font-size: 30px !important;
    }

    h3 {
        font-size: 25px !important;
    }

    div.stButton > button {
        font-size: 18px;
        padding: 0.55rem 1rem;
    }
    </style>
    """,
    unsafe_allow_html=True
)


st.title("🔍 학교 답지 유출 사건 추리 게임")


# -----------------------------
# 게임 진행 상태 초기화
# -----------------------------
DEFAULTS = {
    "visited": {},
    "solved": [],
    "evidences": [],
    "current_hint": "",
    "attempted": [],
    "alibi_output": "",
    "alibi_image": None,
    "quiz_result": "",
    "quiz_question": "",
    "final_accused": False,
    "final_result": "",
    "final_image": None,
    "show_story": False,
}


for key, value in DEFAULTS.items():
    if key not in st.session_state:
        st.session_state[key] = value


# -----------------------------
# 탭 구성
# -----------------------------
tab1, tab2, tab3, tab4 = st.tabs([
    "1️⃣ 사건 개요",
    "2️⃣ 용의자 알리바이 조사",
    "3️⃣ 증거 수집 (퀴즈)",
    "4️⃣ 범인 지목 (최종 추리)"
])


# ==================================================
# 1. 사건 개요
# ==================================================
with tab1:

    st.header("🏫 사건이 발생한 학교")

    school_path = image_or_none(SCHOOL_IMAGE)

    if school_path:
        st.image(school_path, use_container_width=True)
    else:
        st.info("학교 배경 사진을 찾을 수 없습니다.")

    st.markdown(
        """
        # 📖 사건 개요

        시험을 본 2일 후, 전교 꼴등이던 학생이 전교 1등을 하게 되는데...

        이로 인하여 학생들 사이에서 시험 답지가 유출되었다는 소문이 돌기 시작한다.

        성적이 나온 당일 하교 시간, 학생회실에서 의문의 쪽지가 발견된다.

        쪽지에는 전교 꼴등의 사물함에서 시험 답지 같은 종이를 봤다는 내용이 적혀 있었다.

        학생회는 즉시 사물함을 조사했고, 실제로 시험 답지를 찾아냈다.

        이후 학생회는 시험 답지를 빼돌린 진짜 범인을 찾기로 한다!
        """
    )


# ==================================================
# 2. 용의자 알리바이 조사
# ==================================================
with tab2:

    st.header("🔎 용의자를 선택하여 알리바이를 확인하세요.")

    selected_character = st.radio(
        "용의자 목록",
        options=list(ALIBIS.keys()),
        key="alibi_character_radio",
        horizontal=True
    )

    if st.button(
        "🗣️ 알리바이 듣기",
        type="primary",
        key="alibi_button"
    ):

        st.session_state.visited[selected_character] = True

        st.session_state.alibi_output = (
            f"# 🗣️ [{selected_character}의 알리바이]\n\n"
            + "\n\n".join(
                f'"{line}"'
                for line in ALIBIS[selected_character]
            )
        )

        st.session_state.alibi_image = image_or_none(
            CHAR_IMAGES[selected_character]
        )

        if len(st.session_state.visited) == len(ALIBIS):

            st.session_state.alibi_output += (
                "\n\n## ✅ 모든 용의자의 알리바이를 확인했습니다!"
                "\n\n이제 증거를 조사해보세요."
            )

        else:

            unvisited = [
                name
                for name in ALIBIS
                if name not in st.session_state.visited
            ]

            st.session_state.alibi_output += (
                "\n\n⚠️ 아직 확인하지 않은 용의자: "
                + ", ".join(unvisited)
            )

    if st.session_state.alibi_output:

        image_col, text_col = st.columns([1, 2])

        with image_col:

            if st.session_state.alibi_image:
                st.image(
                    st.session_state.alibi_image,
                    caption="용의자",
                    use_container_width=True
                )
            else:
                st.info("해당 용의자 이미지를 찾을 수 없습니다.")

        with text_col:
            st.markdown(st.session_state.alibi_output)


# ==================================================
# 3. 증거 수집 퀴즈
# ==================================================
with tab3:

    st.header("🧩 퀴즈를 맞춰 증거를 획득하세요.")

    st.warning("각 증거의 퀴즈는 한 번만 도전할 수 있습니다.")

    hint_labels = {
        f"{key}. {value['title']}": key
        for key, value in HINTS.items()
    }

    selected_hint_label = st.selectbox(
        "조사할 증거 선택",
        options=["선택하세요"] + list(hint_labels.keys()),
        key="hint_selector"
    )

    selected_hint_key = hint_labels.get(
        selected_hint_label,
        ""
    )

    if st.button(
        "🔎 퀴즈 불러오기",
        key="load_quiz_button"
    ):

        if not selected_hint_key:

            st.session_state.quiz_question = ""
            st.session_state.current_hint = ""

            st.session_state.quiz_result = (
                "⚠️ 조사할 증거를 선택해주세요."
            )

        elif selected_hint_key in st.session_state.attempted:

            st.session_state.quiz_question = ""
            st.session_state.current_hint = ""

            st.session_state.quiz_result = (
                "⚠️ **이미 도전한 증거입니다.**\n\n"
                "각 증거의 퀴즈는 한 번만 도전할 수 있습니다."
            )

        else:

            data = HINTS[selected_hint_key]

            st.session_state.current_hint = selected_hint_key
            st.session_state.quiz_result = ""

            st.session_state.quiz_question = (
                f"# ❓ [{data['title']} 획득 퀴즈]\n\n"
                f"{data['question']}\n\n"
                + "\n".join(data["options"])
            )

    if st.session_state.quiz_result:
        st.markdown(st.session_state.quiz_result)

    if st.session_state.quiz_question:

        st.markdown(st.session_state.quiz_question)

        current_key = st.session_state.current_hint

        already_attempted = (
            current_key in st.session_state.attempted
        )

        answer = st.text_input(
            "정답 입력",
            placeholder="번호 또는 정답을 입력하세요.",
            key="answer_input"
        )

        if st.button(
            "정답 제출",
            type="primary",
            disabled=already_attempted,
            key="submit_quiz_button"
        ):

            if not current_key:

                st.session_state.quiz_result = (
                    "⚠️ 먼저 조사할 증거를 선택해주세요."
                )

            elif current_key in st.session_state.attempted:

                st.session_state.quiz_result = (
                    "⚠️ **이미 도전한 증거입니다.**"
                )

            else:

                data = HINTS[current_key]

                st.session_state.attempted.append(current_key)

                clean_input = (
                    str(answer or "")
                    .strip()
                    .replace(" ", "")
                )

                correct_num = data["num_ans"]

                correct_text = (
                    data["text_ans"].replace(" ", "")
                )

                if (
                    clean_input == correct_num
                    or clean_input == correct_text
                ):

                    st.session_state.solved.append(current_key)

                    st.session_state.evidences.append(
                        data["evidence"]
                    )

                    st.session_state.quiz_result = (
                        "# ⭕ 정답입니다!\n\n"
                        "증거를 획득했습니다.\n\n"
                        + data["evidence"]
                        + "\n\n🔒 **이 문제는 더 이상 도전할 수 없습니다.**"
                    )

                else:

                    st.session_state.quiz_result = (
                        "# ❌ 틀렸습니다!\n\n"
                        "이번에는 증거를 획득하지 못했습니다.\n\n"
                        "🔒 **이 문제는 더 이상 도전할 수 없습니다.**"
                    )

                st.rerun()

    st.divider()

    st.markdown("# 📜 현재까지 확보한 증거 목록")

    if st.session_state.evidences:

        for evidence in st.session_state.evidences:

            st.markdown(evidence)
            st.divider()

    else:

        st.write("아직 확보한 증거가 없습니다.")


# ==================================================
# 4. 최종 범인 지목
# ==================================================
with tab4:

    st.header("🚨 최종 범인을 지목하세요!")

    st.warning(
        "범인 지목은 단 한 번만 가능합니다. 신중하게 선택하세요!"
    )

    final_suspect = st.radio(
        "최종 범인 선택",
        options=list(ALIBIS.keys()),
        key="final_suspect_radio",
        disabled=st.session_state.final_accused
    )

    if st.button(
        "🚨 범인 지목하기!",
        type="primary",
        disabled=st.session_state.final_accused,
        key="accuse_button"
    ):

        st.session_state.final_accused = True

        st.session_state.final_image = image_or_none(
            CHAR_IMAGES[final_suspect]
        )

        if final_suspect == CORRECT_ANSWER:

            st.session_state.final_result = (
                '# 🎉 범인을 잡았습니다!\n\n'
                '## 💬 "어떻게 알았지?"\n\n'
                '모든 증거가 진범을 가리키고 있었습니다.'
            )

        else:

            st.session_state.final_result = (
                f'# ❌ {final_suspect}은(는) 범인이 아닙니다.\n\n'
                '## 💬 "저 아니라고요!"\n\n'
                '범인은 다른 사람입니다.'
            )

    if st.session_state.final_result:

        image_col, result_col = st.columns([1, 2])

        with image_col:

            if st.session_state.final_image:

                st.image(
                    st.session_state.final_image,
                    use_container_width=True
                )

            else:

                st.info("해당 용의자 이미지를 찾을 수 없습니다.")

        with result_col:

            st.markdown(st.session_state.final_result)

        if st.button(
            "📖 스토리 보기",
            type="primary",
            key="story_button"
        ):

            st.session_state.show_story = True

    if st.session_state.show_story:

        st.markdown(FINAL_STORY)

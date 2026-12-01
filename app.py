#학교 답지 유출 사건 추리 게임
# Hugging Face Spaces 웹 배포용

from pathlib import Path
import gradio as gr

# 현재 app.py 파일이 있는 폴더를 기준으로 이미지 경로 설정
BASE_DIR = Path(__file__).resolve().parent
IMAGE_DIR = BASE_DIR / "images"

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


# 용의자 알리바이 확인
def get_alibi(char_name, visited_dict):
    visited_dict = dict(visited_dict or {})

    if not char_name:
        return None, "⚠️ 용의자를 선택해주세요.", visited_dict

    visited_dict[char_name] = True

    result = (
        f"# 🗣️ [{char_name}의 알리바이]\n\n"
        + "\n\n".join(f'"{line}"' for line in ALIBIS[char_name])
    )

    if len(visited_dict) == len(ALIBIS):
        result += (
            "\n\n## ✅ 모든 용의자의 알리바이를 확인했습니다!"
            "\n\n이제 증거를 조사해보세요."
        )
    else:
        unvisited = [
            c for c in ALIBIS if c not in visited_dict
        ]
        result += (
            "\n\n⚠️ 아직 확인하지 않은 용의자: "
            + ", ".join(unvisited)
        )

    return image_or_none(CHAR_IMAGES[char_name]), result, visited_dict


# 퀴즈 불러오기
def load_quiz(hint_key, attempted_list):
    attempted_list = attempted_list or []

    if not hint_key:
        return (
            "⚠️ 조사할 증거를 선택해주세요.",
            "",
            "",
            gr.update(interactive=False)
        )

    if hint_key in attempted_list:
        return (
            "⚠️ **이미 도전한 증거입니다.**\n\n"
            "각 증거의 퀴즈는 한 번만 도전할 수 있습니다.",
            "",
            "",
            gr.update(interactive=False)
        )

    data = HINTS[hint_key]

    question_text = (
        f"# ❓ [{data['title']} 획득 퀴즈]\n\n"
        f"{data['question']}\n\n"
        + "\n".join(data["options"])
    )

    return (
        question_text,
        "",
        hint_key,
        gr.update(interactive=True)
    )


# 퀴즈 정답 제출 및 증거 획득
def submit_quiz(
    user_ans,
    current_hint_key,
    solved_list,
    evidences_list,
    attempted_list
):
    solved_list = list(solved_list or [])
    evidences_list = list(evidences_list or [])
    attempted_list = list(attempted_list or [])

    if not current_hint_key:
        return (
            "⚠️ 먼저 조사할 증거를 선택해주세요.",
            solved_list,
            evidences_list,
            attempted_list,
            "",
            gr.update(interactive=False)
        )

    if current_hint_key in attempted_list:
        return (
            "⚠️ **이미 도전한 증거입니다.**",
            solved_list,
            evidences_list,
            attempted_list,
            "",
            gr.update(interactive=False)
        )

    data = HINTS[current_hint_key]
    attempted_list.append(current_hint_key)

    clean_input = str(user_ans or "").strip().replace(" ", "")
    correct_num = data["num_ans"]
    correct_text = data["text_ans"].replace(" ", "")

    if clean_input == correct_num or clean_input == correct_text:
        solved_list.append(current_hint_key)
        evidences_list.append(data["evidence"])

        result_msg = (
            "# ⭕ 정답입니다!\n\n"
            "증거를 획득했습니다.\n\n"
            + data["evidence"]
            + "\n\n🔒 **이 문제는 더 이상 도전할 수 없습니다.**"
        )

    else:
        result_msg = (
            "# ❌ 틀렸습니다!\n\n"
            "이번에는 증거를 획득하지 못했습니다.\n\n"
            "🔒 **이 문제는 더 이상 도전할 수 없습니다.**"
        )

    evidence_text = (
        "\n\n".join(evidences_list)
        if evidences_list
        else "아직 확보한 증거가 없습니다."
    )

    evidence_board = (
        "# 📜 현재까지 확보한 증거 목록\n\n"
        + evidence_text
    )

    return (
        result_msg,
        solved_list,
        evidences_list,
        attempted_list,
        evidence_board,
        gr.update(interactive=False)
    )


# 최종 범인 지목
def final_accuse(selected_suspect):
    if not selected_suspect:
        return (
            "⚠️ 범인이라고 생각하는 용의자를 선택해주세요.",
            None,
            "",
            gr.update(interactive=True),
            gr.update(interactive=False)
        )

    if selected_suspect == CORRECT_ANSWER:
        result = (
            '# 🎉 범인을 잡았습니다!\n\n'
            '## 💬 "어떻게 알았지?"\n\n'
            '모든 증거가 진범을 가리키고 있었습니다.'
        )
    else:
        result = (
            f'# ❌ {selected_suspect}은(는) 범인이 아닙니다.\n\n'
            '## 💬 "저 아니라고요!"\n\n'
            '범인은 다른 사람입니다.'
        )

    return (
        result,
        image_or_none(CHAR_IMAGES[selected_suspect]),
        "",
        gr.update(interactive=False),
        gr.update(interactive=True)
    )


# Gradio 화면 구성
with gr.Blocks(
    theme=gr.themes.Soft(),
    title="학교 답지 유출 사건",
    css="""
    .gradio-container {font-size: 21px !important;}
    .prose {font-size: 21px !important; line-height: 1.8 !important;}
    h1 {font-size: 38px !important;}
    h2 {font-size: 32px !important;}
    h3 {font-size: 27px !important;}
    .tab-nav button {font-size: 20px !important; padding: 14px 20px !important;}
    button {font-size: 21px !important; padding: 13px 22px !important;}
    input, textarea, label {font-size: 21px !important;}
    """
) as demo:

    # 사용자별 게임 진행 상태
    visited_state = gr.State({})
    solved_state = gr.State([])
    evidences_state = gr.State([])
    current_hint_state = gr.State("")
    attempted_state = gr.State([])

    gr.Markdown("# 🔍 학교 답지 유출 사건 추리 게임")

    # 1. 사건 개요
    with gr.Tab("1️⃣ 사건 개요"):
        gr.Markdown("# 🏫 사건이 발생한 학교")

        school_path = image_or_none(SCHOOL_IMAGE)

        if school_path:
            gr.Image(
                value=school_path,
                show_label=False,
                height=450
            )
        else:
            gr.Markdown(
                "*(학교 배경 사진을 images 폴더에 넣으면 여기에 표시됩니다.)*"
            )

        gr.Markdown("""
# 📖 사건 개요

시험을 본 2일 후, 전교 꼴등이던 학생이 전교 1등을 하게 되는데...

이로 인하여 학생들 사이에서 시험 답지가 유출되었다는 소문이 돌기 시작한다.

성적이 나온 당일 하교 시간, 학생회실에서 의문의 쪽지가 발견된다.

쪽지에는 전교 꼴등의 사물함에서 시험 답지 같은 종이를 봤다는 내용이 적혀 있었다.

학생회는 즉시 사물함을 조사했고, 실제로 시험 답지를 찾아냈다.

이후 학생회는 시험 답지를 빼돌린 진짜 범인을 찾기로 한다!
""")

    # 2. 용의자 알리바이 조사
    with gr.Tab("2️⃣ 용의자 알리바이 조사"):
        gr.Markdown(
            "# 🔎 용의자를 선택하여 알리바이를 확인하세요."
        )

        char_radio = gr.Radio(
            list(ALIBIS.keys()),
            label="용의자 목록"
        )

        alibi_btn = gr.Button(
            "🗣️ 알리바이 듣기",
            variant="primary"
        )

        with gr.Row():
            with gr.Column(scale=1):
                character_image = gr.Image(
                    label="용의자",
                    height=500,
                    type="filepath"
                )

            with gr.Column(scale=2):
                alibi_output = gr.Markdown()

        alibi_btn.click(
            get_alibi,
            inputs=[char_radio, visited_state],
            outputs=[
                character_image,
                alibi_output,
                visited_state
            ]
        )

    # 3. 증거 수집 퀴즈
    with gr.Tab("3️⃣ 증거 수집 (퀴즈)"):
        gr.Markdown(
            "# 🧩 퀴즈를 맞춰 증거를 획득하세요."
        )

        gr.Markdown(
            "⚠️ **각 증거의 퀴즈는 한 번만 도전할 수 있습니다.**"
        )

        hint_dropdown = gr.Dropdown(
            choices=[
                (f"{k}. {v['title']}", k)
                for k, v in HINTS.items()
            ],
            label="조사할 증거 선택"
        )

        load_q_btn = gr.Button("🔎 퀴즈 불러오기")

        quiz_question = gr.Markdown()

        user_answer_input = gr.Textbox(
            label="정답 입력",
            placeholder="번호 또는 정답을 입력하세요."
        )

        submit_q_btn = gr.Button(
            "정답 제출",
            variant="primary",
            interactive=False
        )

        quiz_result = gr.Markdown()

        evidence_board_display = gr.Markdown(
            "# 📜 현재까지 확보한 증거 목록\n\n"
            "아직 확보한 증거가 없습니다."
        )

        load_q_btn.click(
            load_quiz,
            inputs=[hint_dropdown, attempted_state],
            outputs=[
                quiz_question,
                quiz_result,
                current_hint_state,
                submit_q_btn
            ]
        )

        submit_q_btn.click(
            submit_quiz,
            inputs=[
                user_answer_input,
                current_hint_state,
                solved_state,
                evidences_state,
                attempted_state
            ],
            outputs=[
                quiz_result,
                solved_state,
                evidences_state,
                attempted_state,
                evidence_board_display,
                submit_q_btn
            ]
        )

    # 4. 최종 범인 지목
    with gr.Tab("4️⃣ 범인 지목 (최종 추리)"):
        gr.Markdown("# 🚨 최종 범인을 지목하세요!")

        gr.Markdown(
            "⚠️ **범인 지목은 단 한 번만 가능합니다. 신중하게 선택하세요!**"
        )

        final_suspect = gr.Radio(
            list(ALIBIS.keys()),
            label="최종 범인 선택"
        )

        accuse_btn = gr.Button(
            "🚨 범인 지적하기!",
            variant="stop"
        )

        with gr.Row():
            with gr.Column(scale=1):
                final_character_image = gr.Image(
                    show_label=False,
                    height=500,
                    type="filepath"
                )

            with gr.Column(scale=2):
                final_result = gr.Markdown()

        story_btn = gr.Button(
            "📖 스토리 보기",
            variant="primary",
            interactive=False
        )

        final_story = gr.Markdown()

        accuse_btn.click(
            final_accuse,
            inputs=[final_suspect],
            outputs=[
                final_result,
                final_character_image,
                final_story,
                final_suspect,
                story_btn
            ]
        )

        story_btn.click(
            lambda: FINAL_STORY,
            outputs=[final_story]
        )


# Hugging Face Spaces에서는 브라우저를 직접 열지 않고 서버에서 실행
if __name__ == "__main__":
    demo.launch()

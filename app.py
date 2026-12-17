            key="submit_quiz_button"
        ):
            if not current_key:
                st.session_state.quiz_result = "⚠️ 먼저 조사할 증거를 선택해주세요."
            elif current_key in st.session_state.attempted:
                st.session_state.quiz_result = "⚠️ **이미 도전한 증거입니다.**"
            else:
                data = HINTS[current_key]
                st.session_state.attempted.append(current_key)

                clean_input = str(answer or "").strip().replace(" ", "")
                correct_num = data["num_ans"]
                correct_text = data["text_ans"].replace(" ", "")

                if clean_input == correct_num or clean_input == correct_text:
                    st.session_state.solved.append(current_key)
                    st.session_state.evidences.append(data["evidence"])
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


# -----------------------------
# 4. 최종 범인 지목
# -----------------------------
with tab4:
    st.header("🚨 최종 범인을 지목하세요!")
    st.warning("범인 지목은 단 한 번만 가능합니다. 신중하게 선택하세요!")

    final_suspect = st.radio(
        "최종 범인 선택",
        options=list(ALIBIS.keys()),
        key="final_suspect_radio",
        disabled=st.session_state.final_accused
    )

    if st.button(
        "🚨 범인 지적하기!",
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
                st.info("해당 용의자 이미지 파일을 찾을 수 없습니다.")
        with result_col:
            st.markdown(st.session_state.final_result)

        if st.button("📖 스토리 보기", type="primary", key="story_button"):
            st.session_state.show_story = True

    if st.session_state.show_story:
        st.markdown(st.session_state.get("final_story_text", FINAL_STORY))

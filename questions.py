"""Validate uploaded questions before creating answer widgets."""


def validate_questions(questions):
    if not isinstance(questions, list) or not questions:
        raise ValueError("Đề thi phải là danh sách câu hỏi không rỗng.")
    for index, question in enumerate(questions, start=1):
        if not isinstance(question, dict):
            raise ValueError(f"Câu {index} phải là một object.")
        text = question.get("question")
        options = question.get("options")
        answers = question.get("correct_answers")
        kind = question.get("type", "single")
        if not isinstance(text, str) or not text.strip():
            raise ValueError(f"Câu {index} thiếu nội dung.")
        if (
            not isinstance(options, list)
            or len(options) < 2
            or any(not isinstance(option, str) or not option.strip() for option in options)
            or len(set(options)) != len(options)
        ):
            raise ValueError(f"Câu {index} cần ít nhất hai lựa chọn khác nhau.")
        if kind not in ("single", "multiple"):
            raise ValueError(f"Câu {index} có type không hợp lệ.")
        if (
            not isinstance(answers, list)
            or not answers
            or any(type(answer) is not int or not 0 <= answer < len(options) for answer in answers)
            or len(set(answers)) != len(answers)
            or (kind == "single" and len(answers) != 1)
        ):
            raise ValueError(f"Câu {index} có danh sách đáp án đúng không hợp lệ.")
        explanations = question.get("explanations", [])
        if not isinstance(explanations, list) or any(not isinstance(item, str) for item in explanations):
            raise ValueError(f"Câu {index} có explanations không hợp lệ.")
    return questions

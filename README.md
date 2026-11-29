# Quiz Streamlit

A small Vietnamese-language Streamlit app that builds a quiz from a JSON question list and grades submitted answers.

```bash
python -m pip install -r requirements.txt
python -m streamlit run app.py
```

Use the sample shown in the app, then select **Tải đề thi / Cập nhật**. Each question has an ID, text, answer options and a list of zero-based indexes for the correct answers. The app supports single-choice and multiple-choice questions.

Question input is validated before loading. An invalid update preserves the exam already in progress. Run `python -m unittest discover -v` to check input validation.

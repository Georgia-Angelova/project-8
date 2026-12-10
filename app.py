import streamlit as st
import pandas as pd
import json
import os
import random



import streamlit as st
import pandas as pd
import json
import os
import random

# Настройки на страницата
st.set_page_config(
    page_title="Дигитален помощник на учителя",
    page_icon="📚",
    layout="wide"
)

# Заглавие
st.title("📚 Дигитален помощник на учителя")
st.write("Вашият помощник за по-лесно организиране на учебния процес.")

# Файлове за съхранение
STUDENTS_FILE = "students.json"
LESSONS_FILE = "lessons.json"


# Зареждане на информация
def load_data(file_name):
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


# Запазване на информация
def save_data(file_name, data):
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


# Зареждаме учениците и уроците
students = load_data(STUDENTS_FILE)
lessons = load_data(LESSONS_FILE)

# Меню
menu = st.sidebar.selectbox(
    "Избери раздел:",
    [
        "Начало",
        "Ученици",
        "Уроци",
        "Асистент на учителя",
        "Генератор на тестове",
        "Статистика"
    ]
)


# НАЧАЛО
if menu == "Начало":
    st.header("Добре дошли!")

    st.info("Това приложение помага на учителите да организират своята работа.")

    col1, col2 = st.columns(2)

    with col1:
        st.metric("Брой ученици", len(students))

    with col2:
        st.metric("Брой уроци", len(lessons))

    st.subheader("Какво можете да правите?")
    st.write("👩‍🎓 Добавяне и управление на ученици.")
    st.write("📖 Добавяне и управление на уроци.")
    st.write("🤖 Използване на асистент на учителя.")
    st.write("📝 Създаване на тестове.")
    st.write("📊 Проследяване на успеха.")


# УЧЕНИЦИ
elif menu == "Ученици":
    st.header("👩‍🎓 Управление на ученици")

    st.subheader("Добавяне на ученик")

    name = st.text_input("Име и фамилия:")
    student_class = st.text_input("Клас:")
    
    if st.button("Добави ученик"):
        if name.strip() != "" and student_class.strip() != "":
            students.append({
                "name": name,
                "class": student_class,
                "grades": []
            })
            save_data(STUDENTS_FILE, students)
            st.success("Ученикът е добавен успешно!")
            st.rerun()
        else:
            st.warning("Моля, попълнете всички полета.")

    st.divider()
    st.subheader("Списък с ученици")

    if len(students) > 0:
        for i in range(len(students)):
            st.write(
                str(i + 1) + ". " +
                students[i]["name"] +
                " – " + students[i]["class"]
            )

        st.subheader("Добавяне на оценка")

        student_names = [s["name"] for s in students]
        selected_student = st.selectbox("Избери ученик:", student_names)
        grade = st.selectbox("Избери оценка:", [2, 3, 4, 5, 6])

        if st.button("Запиши оценка"):
            for student in students:
                if student["name"] == selected_student:
                    student["grades"].append(grade)
                    save_data(STUDENTS_FILE, students)
                    st.success("Оценката е записана!")
                    st.rerun()
    else:
        st.info("Все още няма добавени ученици.")


# УРОЦИ
elif menu == "Уроци":
    st.header("📖 Управление на уроци")

    lesson_title = st.text_input("Заглавие на урока:")
    subject = st.text_input("Предмет:")
    description = st.text_area("Описание на урока:")

    if st.button("Добави урок"):
        if lesson_title.strip() != "" and subject.strip() != "":
            lessons.append({
                "title": lesson_title,
                "subject": subject,
                "description": description
            })
            save_data(LESSONS_FILE, lessons)
            st.success("Урокът е добавен успешно!")
            st.rerun()
        else:
            st.warning("Попълнете заглавието и предмета.")

    st.divider()
    st.subheader("Всички уроци")

    if len(lessons) > 0:
        for i in range(len(lessons)):
            with st.expander(lessons[i]["title"]):
                st.write("Предмет:", lessons[i]["subject"])
                st.write("Описание:", lessons[i]["description"])
    else:
        st.info("Все още няма добавени уроци.")


# АСИСТЕНТ НА УЧИТЕЛЯ
elif menu == "Асистент на учителя":
    st.header("🤖 Асистент на учителя")

    st.write("Избери каква помощ ти е необходима.")

    task = st.selectbox(
        "Вид помощ:",
        [
            "Идеи за учебен час",
            "Съвети за работа с ученици",
            "Идеи за домашна работа",
            "Мотивация на учениците"
        ]
    )

    if st.button("Покажи съвет"):
        if task == "Идеи за учебен час":
            st.success(
                "Започнете часа с интересен въпрос, "
                "обяснете новия материал и завършете с кратка задача."
            )

        elif task == "Съвети за работа с ученици":
            st.success(
                "Използвайте групова работа, дискусии и "
                "индивидуален подход към всеки ученик."
            )

        elif task == "Идеи за домашна работа":
            st.success(
                "Задайте кратък тест, творческа задача "
                "или упражнение върху изучения материал."
            )

        else:
            st.success(
                "Използвайте похвали, интересни предизвикателства "
                "и практически примери, за да мотивирате учениците."
            )


# ГЕНЕРАТОР НА ТЕСТОВЕ
elif menu == "Генератор на тестове":
    st.header("📝 Генератор на тестове")

    st.write("Допълнителна функционалност на приложението.")

    if len(lessons) > 0:
        lesson_names = [lesson["title"] for lesson in lessons]
        selected_lesson = st.selectbox("Избери урок:", lesson_names)

        questions = st.text_area(
            "Въведи въпросите, по един на ред:"
        )

        if st.button("Генерирай тест"):
            question_list = questions.split("\n")
            question_list = [
                q.strip() for q in question_list if q.strip() != ""
            ]

            if len(question_list) > 0:
                random.shuffle(question_list)

                st.success("Тестът е генериран!")
                st.write("Тема:", selected_lesson)

                for i in range(len(question_list)):
                    st.write(str(i + 1) + ". " + question_list[i])
            else:
                st.warning("Моля, въведи поне един въпрос.")
    else:
        st.info("Първо добави поне един урок в раздел Уроци.")


# СТАТИСТИКА
elif menu == "Статистика":
    st.header("📊 Статистика на класа")

    if len(students) > 0:
        data = []

        for student in students:
            grades = student["grades"]

            if len(grades) > 0:
                average = sum(grades) / len(grades)
            else:
                average = 0

            data.append({
                "Ученик": student["name"],
                "Клас": student["class"],
                "Среден успех": round(average, 2),
                "Брой оценки": len(grades)
            })

        df = pd.DataFrame(data)

        st.dataframe(df, use_container_width=True)

        averages = [
            sum(s["grades"]) / len(s["grades"])
            for s in students if len(s["grades"]) > 0
        ]

        if len(averages) > 0:
            class_average = sum(averages) / len(averages)
            st.metric("Среден успех на класа", round(class_average, 2))

            st.subheader("Графика на средния успех")
            st.bar_chart(
                df.set_index("Ученик")["Среден успех"]
            )
        else:
            st.info("Все още няма въведени оценки.")
    else:
        st.info("Добави ученици, за да видиш статистиката.")


# Долен колонтитул
st.divider()
st.caption("Дигитален помощник на учителя | Създаден със Streamlit")

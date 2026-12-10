
import streamlit as st
import pandas as pd
import json
import os
import random
from datetime import date

# НАСТРОЙКИ
st.set_page_config(
    page_title="Дигитален помощник на учителя",
    page_icon="📚",
    layout="wide"
)

st.title("📚 Дигитален помощник на учителя")
st.write("Една платформа за по-лесна организация на учебния процес.")

# ФАЙЛОВЕ
STUDENTS_FILE = "students.json"
LESSONS_FILE = "lessons.json"
TASKS_FILE = "tasks.json"


# ЗАРЕЖДАНЕ НА ДАННИ
def load_data(file_name):
    if os.path.exists(file_name):
        with open(file_name, "r", encoding="utf-8") as file:
            return json.load(file)
    return []


# ЗАПАЗВАНЕ НА ДАННИ
def save_data(file_name, data):
    with open(file_name, "w", encoding="utf-8") as file:
        json.dump(data, file, ensure_ascii=False, indent=4)


students = load_data(STUDENTS_FILE)
lessons = load_data(LESSONS_FILE)
tasks = load_data(TASKS_FILE)


# МЕНЮ
menu = st.sidebar.selectbox(
    "Избери раздел:",
    [
        "Начало",
        "Ученици",
        "Уроци",
        "Асистент на учителя",
        "Генератор на тестове",
        "Календар на задачите",
        "Статистика"
    ]
)


# НАЧАЛО
if menu == "Начало":

    st.header("Добре дошли!")

    st.info(
        "Дигиталният помощник на учителя събира "
        "на едно място основните инструменти за преподаване."
    )

    col1, col2, col3 = st.columns(3)

    with col1:
        st.metric("Ученици", len(students))

    with col2:
        st.metric("Уроци", len(lessons))

    with col3:
        st.metric("Учебни задачи", len(tasks))

    st.divider()

    st.subheader("Възможности на приложението")

    st.write("👩‍🎓 Управление на ученици и оценки.")
    st.write("📖 Добавяне и съхраняване на уроци.")
    st.write("🤖 Асистент за подготовка на учебни часове.")
    st.write("📝 Генератор на тестове.")
    st.write("📅 Календар на учебните задачи.")
    st.write("📊 Статистика за успеха на класа.")


# УЧЕНИЦИ
elif menu == "Ученици":

    st.header("👩‍🎓 Управление на ученици")

    st.subheader("Добавяне на ученик")

    name = st.text_input("Име и фамилия:")
    student_class = st.text_input("Клас:")

    if st.button("Добави ученик"):

        if name.strip() != "" and student_class.strip() != "":

            students.append({
                "name": name.strip(),
                "class": student_class.strip(),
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

        st.divider()

        st.subheader("Добавяне на оценка")

        student_names = [
            str(i + 1) + ". " + students[i]["name"]
            for i in range(len(students))
        ]

        selected_student = st.selectbox(
            "Избери ученик:",
            student_names
        )

        grade = st.selectbox(
            "Избери оценка:",
            [2, 3, 4, 5, 6]
        )

        if st.button("Запиши оценка"):

            student_index = student_names.index(selected_student)

            students[student_index]["grades"].append(grade)

            save_data(STUDENTS_FILE, students)

            st.success("Оценката е записана!")
            st.rerun()

        st.divider()

        st.subheader("Изтриване на ученик")

        delete_student = st.selectbox(
            "Избери ученик за изтриване:",
            student_names,
            key="delete_student"
        )

        if st.button("Изтрий ученик"):

            student_index = student_names.index(delete_student)

            students.pop(student_index)

            save_data(STUDENTS_FILE, students)

            st.success("Ученикът е изтрит!")
            st.rerun()

    else:
        st.info("Все още няма добавени ученици.")


# УРОЦИ
elif menu == "Уроци":

    st.header("📖 Управление на уроци")

    st.subheader("Добавяне на нов урок")

    lesson_title = st.text_input("Заглавие на урока:")
    subject = st.text_input("Учебен предмет:")
    description = st.text_area("Описание на урока:")

    if st.button("Добави урок"):

        if lesson_title.strip() != "" and subject.strip() != "":

            lessons.append({
                "title": lesson_title.strip(),
                "subject": subject.strip(),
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

        st.divider()

        st.subheader("Изтриване на урок")

        lesson_names = [lesson["title"] for lesson in lessons]

        selected_lesson = st.selectbox(
            "Избери урок:",
            lesson_names
        )

        if st.button("Изтрий урок"):

            lesson_index = lesson_names.index(selected_lesson)

            lessons.pop(lesson_index)

            save_data(LESSONS_FILE, lessons)

            st.success("Урокът е изтрит!")
            st.rerun()

    else:
        st.info("Все още няма добавени уроци.")


# АСИСТЕНТ НА УЧИТЕЛЯ
elif menu == "Асистент на учителя":

    st.header("🤖 Интелигентен асистент на учителя")

    st.write(
        "Асистентът помага при планирането "
        "и подготовката на учебните часове."
    )

    st.divider()

    st.subheader("Създаване на план за урок")

    subject = st.text_input("Учебен предмет:")
    topic = st.text_input("Тема на урока:")

    student_class = st.selectbox(
        "Избери клас:",
        [
            "5 клас", "6 клас", "7 клас", "8 клас",
            "9 клас", "10 клас", "11 клас", "12 клас"
        ]
    )

    duration = st.selectbox(
        "Продължителност на часа:",
        [40, 45, 60, 90]
    )

    if st.button("Създай план за урок"):

        if subject.strip() != "" and topic.strip() != "":

            st.success("Планът за урока е създаден!")

            st.subheader("📚 План на учебния час")

            st.write("**Предмет:**", subject)
            st.write("**Тема:**", topic)
            st.write("**Клас:**", student_class)
            st.write("**Времетраене:**", str(duration), "минути")

            st.subheader("1. Цели на урока")

            st.write("- Усвояване на нови знания.")
            st.write("- Разбиране на основните понятия.")
            st.write("- Прилагане на наученото.")

            st.subheader("2. Ход на урока")

            st.write(
                "**Въведение:** Запознаване с темата и "
                "поставяне на основен въпрос."
            )

            st.write(
                "**Основна част:** Обяснение на новия материал "
                "и представяне на примери."
            )

            st.write(
                "**Практическа дейност:** Решаване на задачи "
                "и работа по групи."
            )

            st.write(
                "**Заключение:** Обобщение и проверка на знанията."
            )

            st.subheader("3. Идеи за дейности")

            st.write("- Работа по двойки.")
            st.write("- Обсъждане на интересен въпрос.")
            st.write("- Практическа задача по темата.")

            st.subheader("4. Домашна работа")

            st.write(
                "Подготви кратко упражнение или проучване "
                "по темата: " + topic
            )

            st.subheader("5. Въпроси за проверка")

            st.write("1. Какво научихте по темата?")
            st.write("2. Кои са основните понятия?")
            st.write("3. Можете ли да дадете пример?")

        else:
            st.warning("Моля, въведете предмет и тема.")

    st.divider()

    st.subheader("💡 Допълнителни идеи")

    task = st.selectbox(
        "От каква помощ се нуждаете?",
        [
            "Идеи за интересен учебен час",
            "Мотивация на учениците",
            "Идеи за домашна работа",
            "Методи за групова работа"
        ]
    )

    if st.button("Предложи идеи"):

        if task == "Идеи за интересен учебен час":

            st.info(
                "Започнете с любопитен въпрос, използвайте "
                "изображения, игри и практически примери."
            )

        elif task == "Мотивация на учениците":

            st.info(
                "Използвайте поощрения, предизвикателства "
                "и интересни задачи."
            )

        elif task == "Идеи за домашна работа":

            st.info(
                "Предложете творчески проект, проучване "
                "или практически упражнения."
            )

        else:

            st.info(
                "Разделете учениците на малки групи. "
                "Всяка група може да получи различна задача."
            )


# ГЕНЕРАТОР НА ТЕСТОВЕ
elif menu == "Генератор на тестове":

    st.header("📝 Генератор на тестове")

    st.write("Създавайте тестове за проверка на знанията.")

    if len(lessons) > 0:

        lesson_names = [lesson["title"] for lesson in lessons]

        selected_lesson = st.selectbox(
            "Избери урок:",
            lesson_names
        )

        questions = st.text_area(
            "Въведи въпросите, по един на ред:"
        )

        if st.button("Генерирай тест"):

            question_list = questions.split("\n")

            question_list = [
                q.strip()
                for q in question_list
                if q.strip() != ""
            ]

            if len(question_list) > 0:

                random.shuffle(question_list)

                st.success("Тестът е генериран!")

                st.write("**Тема:**", selected_lesson)

                for i in range(len(question_list)):

                    st.write(
                        str(i + 1) + ". " + question_list[i]
                    )

            else:
                st.warning("Въведи поне един въпрос.")

    else:
        st.info("Първо добави урок в раздел Уроци.")


# КАЛЕНДАР НА УЧЕБНИТЕ ЗАДАЧИ
elif menu == "Календар на задачите":

    st.header("📅 Календар на учебните задачи")

    st.write(
        "Организирай контролни, изпитвания и домашни работи."
    )

    st.subheader("Добавяне на задача")

    task_name = st.text_input("Наименование на задачата:")

    task_type = st.selectbox(
        "Вид на задачата:",
        [
            "Контролно",
            "Изпитване",
            "Домашна работа",
            "Друго"
        ]
    )

    task_date = st.date_input(
        "Избери дата:",
        value=date.today()
    )

    if st.button("Добави задача"):

        if task_name.strip() != "":

            tasks.append({
                "name": task_name.strip(),
                "type": task_type,
                "date": str(task_date)
            })

            save_data(TASKS_FILE, tasks)

            st.success("Задачата е добавена!")
            st.rerun()

        else:
            st.warning("Въведи наименование на задачата.")

    st.divider()

    st.subheader("📋 Предстоящи учебни задачи")

    if len(tasks) > 0:

        tasks.sort(key=lambda x: x["date"])

        for i in range(len(tasks)):

            if tasks[i]["date"] >= str(date.today()):

                st.write(
                    "📅 " + tasks[i]["date"]
                    + " | " + tasks[i]["type"]
                    + " | " + tasks[i]["name"]
                )

        st.subheader("Всички записани задачи")

        for i in range(len(tasks)):

            st.write(
                str(i + 1) + ". "
                + tasks[i]["date"]
                + " – " + tasks[i]["name"]
            )

        st.divider()

        st.subheader("Изтриване на задача")

        task_options = [
            str(i + 1) + ". " + tasks[i]["name"]
            + " – " + tasks[i]["date"]
            for i in range(len(tasks))
        ]

        selected_task = st.selectbox(
            "Избери задача за изтриване:",
            task_options
        )

        if st.button("Изтрий задача"):

            task_index = task_options.index(selected_task)

            tasks.pop(task_index)

            save_data(TASKS_FILE, tasks)

            st.success("Задачата е изтрита!")
            st.rerun()

    else:
        st.info("Все още няма добавени задачи.")


# СТАТИСТИКА
elif menu == "Статистика":

    st.header("📊 Статистика на класа")

    if len(students) > 0:

        data = []

        all_grades = []

        for student in students:

            grades = student["grades"]

            if len(grades) > 0:

                average = sum(grades) / len(grades)
                all_grades.extend(grades)

            else:
                average = 0

            data.append({
                "Ученик": student["name"],
                "Клас": student["class"],
                "Среден успех": round(average, 2),
                "Брой оценки": len(grades)
            })

        df = pd.DataFrame(data)

        st.dataframe(
            df,
            use_container_width=True
        )

        if len(all_grades) > 0:

            class_average = sum(all_grades) / len(all_grades)

            st.metric(
                "Среден успех на класа",
                round(class_average, 2)
            )

            st.subheader("Графика на средния успех")

            st.bar_chart(
                df.set_index("Ученик")["Среден успех"]
            )

        else:
            st.info("Все още няма въведени оценки.")

    else:
        st.info("Добави ученици, за да видиш статистиката.")


# КРАЙ
st.divider()

st.caption(
    "Дигитален помощник на учителя | Създаден със Streamlit"
)

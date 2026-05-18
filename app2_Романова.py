import pandas as pd
import streamlit as st
from numpy.random import default_rng as rng
import requests
from pandas.api.types import is_numeric_dtype
import io

file = st.file_uploader("Загрузите файл с таблицей", type=["csv", "xls", "xlsx"])
if file is None:
    st.stop()
    df = None
if file.name.endswith(".csv"):
    df = pd.read_csv(file)
elif file.name.endswith(".xls") or file.name.endswith(".xlsx"):
    df = pd.read_excel(file)

if file is not None:
    selected_columns = df.columns.tolist()
    date_columns = df.select_dtypes(include=['datetime64']).columns.tolist()
    for col in date_columns:
        df[col] = pd.to_datetime(df[col], format='%Y-%m-%d')
    with st.sidebar:
        st.header("Настройки отображения")
        selected_columns = st.multiselect(
            "Выберите столбцы для отображения:",
            options=selected_columns,
            default=selected_columns
        )
        numeric_columns = [col for col in df.columns if is_numeric_dtype(df[col])]
        col = st.selectbox('Выберите столбец для статистического анализа', options=numeric_columns)
        selected_pair = st.multiselect(
            "Выберите пару столбцов для визуализации:",
            options=numeric_columns,
            max_selections=2,
            default=[numeric_columns[0],numeric_columns[1]]
        )
        chart_type = st.radio(
            "Выберите тип графика:",
            ["Линейный", "Диаграмма рассеяния"],
            index=0
        )
        col_one = st.selectbox('Выберите отдельный столбец для построения статистических графиков:', options=numeric_columns)
        chart_type_one = st.radio(
            "Выберите тип графика для отдельного столбца:",
            ['Линейный', 'Столбчатый','Диаграмма рассеяния'],
            index=0
        )
    st.dataframe(df[selected_columns], hide_index=False)


is_statistics = st.button("Рассчитать статистические значения")
if is_statistics:
    mean_value = round(df[col].mean(), 2)
    median_value = round(df[col].median(), 2)
    std_deviation = round(df[col].std(), 2)
    st.write(f"Среднее столбца {col}: {mean_value}")
    st.write(f"Медиана столбца {col}: {median_value}")
    st.write(f"Стандартное отклонение столбца {col}: {std_deviation}")

is_graphic = st.button("Построить график зависимости выбранной пары столбцов")
if is_graphic:
    if len(selected_pair) == 2:
        if chart_type == 'Линейный':
            st.line_chart(df, x=selected_pair[0], y=selected_pair[1], x_label=selected_pair[0], y_label=selected_pair[1])
        else:
            st.scatter_chart(df, x=selected_pair[0], y=selected_pair[1], x_label=selected_pair[0], y_label=selected_pair[1])
    else:
        st.write('Ошибка!!! Необходимо выбрать 2 столбца!!!')

is_graphic_one = st.button("Построить график для отдельного столбца")
if is_graphic_one:
    if chart_type_one == 'Линейный':
        st.line_chart(df[col_one], x_label='Index', y_label=col_one)
    elif chart_type_one == 'Столбчатый':
        st.bar_chart(df[col_one], x_label='Index', y_label=col_one)
    else:
        st.scatter_chart(df[col_one], x_label='Index', y_label=col_one)








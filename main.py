import streamlit as st
from scrapy import (getting_html,
                    getting_body,
                    cleaning_body,
                    splitting_dom
                    )
from parse import extract_information

st.title('AI Data Scrapper')
url = st.text_input('Please enter your url')

button = st.button('Scrape')

if button:
    st.write('Scrapping..')
    result = getting_html(url)
    body = getting_body(result)
    clean = cleaning_body(body)

    st.session_state.dom_content = clean

    with st.expander('Vew DOM'):
        st.text_area('DOM',clean,height=300)

if 'dom_content' in st.session_state:
    prompt = st.text_area('Enter what you want')
    prompt_button = st.button('Execute')
    if prompt_button:
        if prompt:
            batch = splitting_dom(st.session_state.dom_content)
            extracted_info = extract_information(batch,prompt)
            st.text_area('Extracted Information',extracted_info,height=300)


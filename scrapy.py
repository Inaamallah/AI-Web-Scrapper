import selenium.webdriver as webdriver
import time
from bs4 import BeautifulSoup

def getting_html(website):
    print('Launching Browser...')
    driver = webdriver.Chrome()
    try:
        driver.get(website)
        print('Page Loaded Successfully...')
        time.sleep(10)
        html = driver.page_source
        return html
    except Exception as e:
        print('Error Occured..')
    finally:
        driver.quit()

def getting_body(html):
    soup = BeautifulSoup(html,'html.parser')
    body_content = soup.body

    if body_content:
        return str(body_content)
    return ""

def cleaning_body(body):
    soup = BeautifulSoup(body,'html.parser')

    for irrelevant in soup(['style','script']):
        irrelevant.extract()
    
    cleaned_content = soup.get_text(separator="\n")
    cleaned_content = '\n'.join(
        line.strip() for line in cleaned_content.splitlines() if line.strip()
    )
    

    return cleaned_content

def splitting_dom(dom,max_length = 6000):
    batches=[]
    for i in range(0,len(dom),max_length):
        batch = dom[i:i+max_length]
        batches.append(batch)
    return batches





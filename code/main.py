# 第一步获取id
# 第二步进入首页
# 第三步获取各部分数据及遍历更多页

import json
import random
import string
import time
import traceback
import urllib.parse

import pandas as pd
import requests
import tqdm
from loguru import logger
from lxml import etree

from MySqlClient import MySqlClient
from rag_api_utils import query_dataset, create_text_collection
from utils import save_company_info


def get_code():
    return ''.join(random.sample(string.ascii_letters + string.digits, 4))


def s_getid(mysql_client, dataset_dict, keyword):
    try:
        q = urllib.parse.quote(keyword)
        # print(keyword)
        # print(q)
        # exit()
        url = f"https://www.tianyancha.com/nsearch?key={q}"

        headers = {
            "accept": "text/html,application/xhtml+xml,application/xml;q=0.9,image/avif,image/webp,image/apng,*/*;q=0.8,application/signed-exchange;v=b3;q=0.9",
            "accept-encoding": "gzip, deflate, br",
            "accept-language": "zh-CN,zh;q=0.9",
            "sec-ch-ua": "\"Google Chrome\";v=\"129\", \"Not=A;Brand\";v=\"8\", \"Chromium\";v=\"129\"",
            "user-agent": "Mozilla/5.0 (Windows NT 10.0; Win64; x64) AppleWebKit/537.36 (KHTML, like Gecko) Chrome/129.0.0.0 Safari/537.36",
            "Cookie": 'HWWAFSESID=32c2a20ba36cb639845; HWWAFSESTIME=1728807758347; csrfToken=LttcMC2OjNTnorc_fNwKH5pO; CUID=f702448020df2ede3c93c0326f3e2c09; TYCID=50fbff70893c11ef90f255142fb24550; sajssdk_2015_cross_new_user=1; Hm_lvt_e92c8d65d92d534b0fc290df538b4758=1728807762; HMACCOUNT=B575FA3CD7EC5323; bannerFlag=true; ssuid=2562439313; _ga=GA1.2.1103262685.1728808239; _gid=GA1.2.1392362671.1728808239; tyc-user-phone=%255B%252216583199793%2522%255D; sensorsdata2015jssdkcross=%7B%22distinct_id%22%3A%22286973644%22%2C%22first_id%22%3A%2219284f8f76a864-06610ff16439078-26001051-2073600-19284f8f76bb24%22%2C%22props%22%3A%7B%22%24latest_traffic_source_type%22%3A%22%E7%9B%B4%E6%8E%A5%E6%B5%81%E9%87%8F%22%2C%22%24latest_search_keyword%22%3A%22%E6%9C%AA%E5%8F%96%E5%88%B0%E5%80%BC_%E7%9B%B4%E6%8E%A5%E6%89%93%E5%BC%80%22%2C%22%24latest_referrer%22%3A%22%22%7D%2C%22identities%22%3A%22eyIkaWRlbnRpdHlfY29va2llX2lkIjoiMTkyODRmOGY3NmE4NjQtMDY2MTBmZjE2NDM5MDc4LTI2MDAxMDUxLTIwNzM2MDAtMTkyODRmOGY3NmJiMjQiLCIkaWRlbnRpdHlfbG9naW5faWQiOiIyODY5NzM2NDQifQ%3D%3D%22%2C%22history_login_id%22%3A%7B%22name%22%3A%22%24identity_login_id%22%2C%22value%22%3A%22286973644%22%7D%2C%22%24device_id%22%3A%2219284f8f76a864-06610ff16439078-26001051-2073600-19284f8f76bb24%22%7D; tyc-user-info=%7B%22state%22%3A%224%22%2C%22vipManager%22%3A%220%22%2C%22mobile%22%3A%2216624603516%22%2C%22userId%22%3A%22286973644%22%2C%22isExpired%22%3A%220%22%7D; tyc-user-info-save-time=1728815804468; auth_token=eyJhbGciOiJIUzUxMiJ9.eyJzdWIiOiIxNjYyNDYwMzUxNiIsImlhdCI6MTcyODgxNTgwNSwiZXhwIjoxNzMxNDA3ODA1fQ.PjVJM1j0MboQQdNcxMBKA8XmDn5dhSCcYYZIqNe3tYTu8n5QEtcdf9XXahrkbSHal0XYiWpHV8Vc-KESiDJcbw; searchSessionId=1728822055.27202863; Hm_lpvt_e92c8d65d92d534b0fc290df538b4758=1728822056'
        }
        r = requests.get(url=url, headers=headers)
        # 取出数据
        # print(r.text)
        # exit()
        
        c_list = etree.HTML(r.text)
        with open(f'list.html', 'w', encoding='utf-8') as write_file:
            write_file.write(r.text)
        # exit()
        j_data = c_list.xpath('//script[@id="__NEXT_DATA__"]/text()')[0]
        j_s = json.loads(j_data)
        # print(j_s)
        # exit()
        company_list = j_s["props"]["pageProps"]["dehydratedState"]["queries"][2]["state"]["data"]['data'][
            "companyList"]
        # if len(company_list) ==0:
        #     continue
        # company = company_list[0]
        for company in company_list:
            # 数据库实时更新
            # print(company_list)
            # exit()
            company_name, rag_dataset_str = save_company_info(mysql_client, company)
            # exit()
            logger.info(rag_dataset_str)
            dataset_name = fr'公司知识库test1'
            text_collection_name = fr'{company_name}_{get_code()}'
            # 知识库接口2 往知识库传入数据
            create_text_collection(text_collection_name, dataset_dict[dataset_name], rag_dataset_str)
            # exit()
            break
        time.sleep(random.random() * 2)

    except Exception as e:
        logger.info(f"{e}_{keyword}_搜索报错")
        traceback.print_exc()


if __name__ == '__main__':
    path = r"./input/testCompany2.xlsx"
    df = pd.read_excel(path)
    name = df.iloc[0:, 0].values.tolist()
    mysql_client = MySqlClient(host="192.168.31.16", port=3309, user='root', password='123456',
                               database='tianyancha_test', charset='utf8mb4')
    # 稍后讲解 todo
    # 知识库接口1 查询知识库
    dataset_dict = query_dataset()
    # print(dataset_dict)
    # exit()

    for keyword in tqdm.tqdm(name):
        s_getid(mysql_client, dataset_dict, keyword)

import time
from loguru import logger


def save_company_info(mysql_client, company):
    """

    :param mysql_client:
    :param company:
    :return:
    """

    company_name = company.get('name', '').replace('<em>', '').replace('</em>', '')
    legalPersonName = company.get('legalPersonName', '')
    estiblishTime = company.get('estiblishTime', '')
    regCapital = company.get('regCapital', '')
    regStatus = company.get('regStatus', '')
    creditCode = company.get('creditCode', '')
    businessScope = company.get('businessScope', '')
    regLocation = company.get('regLocation', '').replace('<em>', '').replace('</em>', '')
    phoneList = company.get('phoneList', [])
    phoneList = ','.join(phoneList)
    estiblishTime = time.strptime(estiblishTime[:-2], '%Y-%m-%d %H:%M:%S')
    estiblishTimeStr = time.strftime('%Y-%m-%d %H:%M:%S', estiblishTime)
    # print(company_name, legalPersonName, regCapital, regStatus, creditCode, businessScope, regLocation, phoneList, estiblishTimeStr)
    # exit()
    company_info_sql = (f"insert into tianyancha_test.company_info(companyName, legalPersonName,regCapital,regStatus,"
                        f"creditCode, businessScope,regLocation, phoneList, establishTime) "
                        f"values(%s,%s,%s,%s,%s,%s,%s,%s,%s)")
    company_info_id = mysql_client.insert(company_info_sql,
                                          (company_name, legalPersonName, regCapital, regStatus, creditCode,
                                           businessScope, regLocation, phoneList, estiblishTimeStr))
    if company_info_id is None:
        logger.error(f"插入公司信息失败：{company}")
        return None, None
    return company_name, f"{company_name}成立于{estiblishTime.tm_year}年{estiblishTime.tm_mon}月{estiblishTime.tm_mday}日，位于{regLocation}，其法人为{legalPersonName}，其注册资金为{regCapital}，其统一社会信用代码为：{creditCode}，其经营状态为{regStatus}，其联系方式为：{phoneList}，其经营范围包括{businessScope}"

# coding=utf-8
"""
使用DBUtils数据库连接池中的连接，操作数据库
OperationalError: (2006, ‘MySQL server has gone away’)
"""
import traceback

import pymysql
from dbutils.pooled_db import PooledDB
from loguru import logger

pymysql.install_as_MySQLdb()


class MySqlClient(object):
    __pool = None

    def __init__(self,
                 creator=pymysql,
                 maxconnections=6,
                 mincached=2,  
                 maxcached=5,  
                 maxshared=3,
                 blocking=True,
                 maxusage=None,
                 setsession=None,
                 ping=0,
                 host='127.0.0.1',
                 port=3306,
                 user='root',
                 password='',
                 database='',
                 charset='utf8'):
        super().__init__()
        if setsession is None:
            setsession = []
        if not self.__pool:
            self.__pool = PooledDB(
                creator=creator, maxconnections=maxconnections, mincached=mincached, maxcached=maxcached,
                maxshared=maxshared, blocking=blocking, maxusage=maxusage, setsession=setsession, ping=ping, host=host,
                port=port, user=user, password=password, database=database, charset=charset
            )

    @staticmethod
    def close(_cursor, _conn):
        try:
            _cursor.close()
            _conn.close()
        except Exception as e:
            logger.error(f"close mysql error {e}")
            traceback.print_exc()

    def select_many(self, sql, param=()):
        """
        查询多个结果
        :param sql: qsl语句
        :param param: sql参数
        :return: 结果数量和查询结果集
        """
        _conn = self.__pool.connection()
        _cursor = _conn.cursor()
        count = _cursor.execute(sql, param)
        result = _cursor.fetchall()
        self.close(_conn, _cursor)
        return count, result

    def insert(self, sql, param=()):
        _conn = self.__pool.connection()
        _cursor = _conn.cursor()
        try:
            _cursor.execute(sql, param)
        except Exception as e:
            logger.error(f"{param} {e}")
            # traceback.print_exc()
        _id = _cursor.lastrowid
        _conn.commit()
        self.close(_conn, _cursor)
        return _id

    def insert_batch(self, sql, param=()):
        _conn = self.__pool.connection()
        _cursor = _conn.cursor()
        try:
            _cursor.executemany(sql, param)
        except Exception as e:
            logger.error(f"{param} {e}")
            # traceback.print_exc()
        _id = _cursor.lastrowid
        _conn.commit()
        self.close(_conn, _cursor)
        return _id

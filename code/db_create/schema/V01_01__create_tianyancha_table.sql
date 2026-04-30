DROP TABLE IF EXISTS `company_info`;
CREATE TABLE `company_info`
(
    `id`              bigint(15) unsigned NOT NULL AUTO_INCREMENT comment '自增id',
    `companyName`     varchar(50)       DEFAULT '' COMMENT '公司名称',
    `legalPersonName` varchar(10)       DEFAULT '' COMMENT '公司法人',
    `regCapital`      varchar(50)       DEFAULT '' COMMENT '公司注册资金',
    `regStatus`       varchar(5)        DEFAULT '' COMMENT '公司经营状态',
    `creditCode`      varchar(100)      DEFAULT '' COMMENT '公司统一社会信用代码',
    `businessScope`   TEXT comment '公司经营范围',
    `regLocation`     varchar(1000)     DEFAULT '' comment '公司注册地址',
    `phoneList`       varchar(100)      DEFAULT '' comment '公司联系方式',
    `establishTime`   datetime          DEFAULT null COMMENT '公司建立时间',
    `is_deleted`      tinyint unsigned NOT NULL DEFAULT 0 comment '是否逻辑删除 1删除，0不删除',
    `gmt_create`      datetime not NULL DEFAULT CURRENT_TIMESTAMP comment '数据创建时间',
    `gmt_modified`    datetime not NULL DEFAULT CURRENT_TIMESTAMP ON UPDATE CURRENT_TIMESTAMP comment '更新时间',
    PRIMARY KEY (`id`)
) ENGINE=InnoDB DEFAULT CHARSET=utf8mb4 COMMENT='公司信息表';
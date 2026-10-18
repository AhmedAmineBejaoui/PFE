-- à exécuter en SYS / SYSTEM (SYSDBA)
grant create session to RAPRD;
grant create table to RAPRD;
grant create sequence to RAPRD;
grant create view to RAPRD;
grant create procedure to RAPRD;
grant unlimited tablespace to RAPRD;

ALTER USER RAPRD IDENTIFIED BY simplepass ACCOUNT UNLOCK;




SELECT username, account_status FROM dba_users WHERE username='RAPRD';


create table ra_t_tmp_mmg(
AGGREGATION_GROUP varchar2(255 char), 
APN varchar2(255 char), 
A_IMSI varchar2(255 char), 
A_MSISDN varchar2(255 char), 
A_MSISDN_ORIG varchar2(255 char), 
BEARER_SERVICE varchar2(255 char), 
B_DATASOURCE varchar2(255 char), 
B_IMSI varchar2(255 char), 
B_MSISDN varchar2(255 char), 
B_MSISDN_ORIG varchar2(255 char), 
CALL_REFERENCE varchar2(255 char), 
CALL_TYPE varchar2(255 char), 
CAUSE_FOR_CLOSING varchar2(255 char), 
CDR_SEARCH_DETAIL_ID varchar2(255 char), 
CELL_ID varchar2(255 char), 
CGI_ID_KEY varchar2(255 char), 
CHARGE_AMNT_STEP varchar2(255 char), 
CHARGE_AMOUNT_ORIG varchar2(255 char), 
C_NUM varchar2(255 char), 
C_NUM_ORIG varchar2(255 char), 
DATA_VOLUME varchar2(255 char), 
DATA_VOLUME_DOWN varchar2(255 char), 
DATA_VOLUME_UP varchar2(255 char), 
DURATION_STEP varchar2(255 char), 
ESTIMATED_AMOUNT varchar2(255 char), 
EVENT_DURATION varchar2(255 char), 
EVENT_STATUS varchar2(255 char), 
EVENT_TYPE varchar2(255 char), 
EVENT_TYPE_ORIG varchar2(255 char), 
FILENAME varchar2(255 char), 
FILTER_CODE varchar2(255 char), 
IMEI varchar2(255 char), 
LAST_PARTIAL varchar2(255 char), 
NE varchar2(255 char), 
ORIG_START_TIME varchar2(255 char), 
PARTIAL_SEQ_ID varchar2(255 char), 
PARTNER varchar2(255 char), 
PARTNER_CODE varchar2(255 char), 
PGW_ADDRESS varchar2(255 char), 
PRICE_PLAN_CODE varchar2(255 char), 
PROC_DATE varchar2(255 char), 
PROC_HOUR varchar2(255 char), 
RADIO_TYPE varchar2(255 char), 
RATE_CODE varchar2(255 char), 
RECORD_ID varchar2(255 char), 
RECORD_STATUS varchar2(255 char), 
RECORD_TYPE varchar2(255 char), 
ROAMING_TYPE varchar2(255 char), 
SERVED_MSRN varchar2(255 char), 
SERVICE_ID varchar2(255 char), 
SERVICE_PARTNER varchar2(255 char), 
SERVICE_TYPE varchar2(255 char), 
SGSN_ADDRESS varchar2(255 char), 
SMS_CENTRE varchar2(255 char), 
START_DATE_TIME_HOME varchar2(255 char), 
START_TIME varchar2(255 char), 
SUBSCRIBER_TYPE varchar2(255 char), 
TELESERVICE varchar2(255 char), 
TEST_FLAG varchar2(255 char), 
TON_A varchar2(255 char), 
TON_B varchar2(255 char), 
TON_C varchar2(255 char), 
TRAFFIC_TYPE varchar2(255 char), 
TRUNK_IN varchar2(255 char), 
TRUNK_OUT varchar2(255 char)
);



select * from ra_t_tmp_mmg;


DESC RA_T_TMP_MMG;




select
  sys_context('USERENV','SERVER_HOST') as server_host,
  sys_context('USERENV','SERVICE_NAME') as service_name,
  sys_context('USERENV','CON_NAME') as con_name,
  sys_context('USERENV','DB_NAME') as db_name,
  user as username
from dual;



create table ra_t_tmp_mmg(
AGGREGATION_GROUP varchar2(255 char), 
APN varchar2(255 char), 
A_IMSI varchar2(255 char), 
A_MSISDN varchar2(255 char), 
A_MSISDN_ORIG varchar2(255 char), 
BEARER_SERVICE varchar2(255 char), 
B_DATASOURCE varchar2(255 char), 
B_IMSI varchar2(255 char), 
B_MSISDN varchar2(255 char), 
B_MSISDN_ORIG varchar2(255 char), 
CALL_REFERENCE varchar2(255 char), 
CALL_TYPE varchar2(255 char), 
CAUSE_FOR_CLOSING varchar2(255 char), 
CDR_SEARCH_DETAIL_ID varchar2(255 char), 
CELL_ID varchar2(255 char), 
CGI_ID_KEY varchar2(255 char), 
CHARGE_AMNT_STEP varchar2(255 char), 
CHARGE_AMOUNT_ORIG varchar2(255 char), 
C_NUM varchar2(255 char), 
C_NUM_ORIG varchar2(255 char), 
DATA_VOLUME varchar2(255 char), 
DATA_VOLUME_DOWN varchar2(255 char), 
DATA_VOLUME_UP varchar2(255 char), 
DURATION_STEP varchar2(255 char), 
ESTIMATED_AMOUNT varchar2(255 char), 
EVENT_DURATION varchar2(255 char), 
EVENT_STATUS varchar2(255 char), 
EVENT_TYPE varchar2(255 char), 
EVENT_TYPE_ORIG varchar2(255 char), 
FILENAME varchar2(255 char), 
FILTER_CODE varchar2(255 char), 
IMEI varchar2(255 char), 
LAST_PARTIAL varchar2(255 char), 
NE varchar2(255 char), 
ORIG_START_TIME varchar2(255 char), 
PARTIAL_SEQ_ID varchar2(255 char), 
PARTNER varchar2(255 char), 
PARTNER_CODE varchar2(255 char), 
PGW_ADDRESS varchar2(255 char), 
PRICE_PLAN_CODE varchar2(255 char), 
PROC_DATE varchar2(255 char), 
PROC_HOUR varchar2(255 char), 
RADIO_TYPE varchar2(255 char), 
RATE_CODE varchar2(255 char), 
RECORD_ID varchar2(255 char), 
RECORD_STATUS varchar2(255 char), 
RECORD_TYPE varchar2(255 char), 
ROAMING_TYPE varchar2(255 char), 
SERVED_MSRN varchar2(255 char), 
SERVICE_ID varchar2(255 char), 
SERVICE_PARTNER varchar2(255 char), 
SERVICE_TYPE varchar2(255 char), 
SGSN_ADDRESS varchar2(255 char), 
SMS_CENTRE varchar2(255 char), 
START_DATE_TIME_HOME varchar2(255 char), 
START_TIME varchar2(255 char), 
SUBSCRIBER_TYPE varchar2(255 char), 
TELESERVICE varchar2(255 char), 
TEST_FLAG varchar2(255 char), 
TON_A varchar2(255 char), 
TON_B varchar2(255 char), 
TON_C varchar2(255 char), 
TRAFFIC_TYPE varchar2(255 char), 
TRUNK_IN varchar2(255 char), 
TRUNK_OUT varchar2(255 char)
);


 select * from ra_t_tmp_mmg;

CREATE TABLE LOAD_AUDIT (
  ID         NUMBER GENERATED BY DEFAULT AS IDENTITY PRIMARY KEY,
  SOURCE_DIR VARCHAR2(10),
  FILE_NAME  VARCHAR2(255),
  FILE_SIZE  NUMBER,
  STATUS     VARCHAR2(20),   -- DOWNLOADED / ERROR / SUCCESS / SKIPPED
  ROWS_CSV   NUMBER,
  ROWS_DB    NUMBER,
  LOAD_TS    DATE DEFAULT SYSDATE,
  MESSAGE    VARCHAR2(4000)
);

CREATE UNIQUE INDEX UX_LOAD_AUDIT
ON LOAD_AUDIT (SOURCE_DIR, FILE_NAME, FILE_SIZE);







create table ra_t_tmp_occ(
AGGREGATION_GROUP varchar2(255 char),
APN varchar2(255 char),
A_IMSI varchar2(255 char),
A_MSISDN varchar2(255 char),
A_MSISDN_ORIG varchar2(255 char),
BEARER_SERVICE varchar2(255 char),
B_DATASOURCE varchar2(255 char),
B_IMSI varchar2(255 char),
B_MSISDN varchar2(255 char),
B_MSISDN_ORIG varchar2(255 char),
CALL_REFERENCE varchar2(255 char),
CALL_TYPE varchar2(255 char),
CAUSE_FOR_CLOSING varchar2(255 char),
CDR_SEARCH_DETAIL_ID varchar2(255 char),
CELL_ID varchar2(255 char),
CGI_ID_KEY varchar2(255 char),
CHARGE_AMNT_STEP varchar2(255 char),
CHARGE_AMOUNT_ORIG varchar2(255 char),
C_NUM varchar2(255 char),
C_NUM_ORIG varchar2(255 char),
DATA_VOLUME varchar2(255 char),
DATA_VOLUME_DOWN varchar2(255 char),
DATA_VOLUME_UP varchar2(255 char),
DURATION_STEP varchar2(255 char),
ESTIMATED_AMOUNT varchar2(255 char),
EVENT_DURATION varchar2(255 char),
EVENT_STATUS varchar2(255 char),
EVENT_TYPE varchar2(255 char),
EVENT_TYPE_ORIG varchar2(255 char),
FILENAME varchar2(255 char),
FILTER_CODE varchar2(255 char),
IMEI varchar2(255 char),
LAST_PARTIAL varchar2(255 char),
NE varchar2(255 char),
ORIG_START_TIME varchar2(255 char),
PARTIAL_SEQ_ID varchar2(255 char),
PARTNER varchar2(255 char),
PARTNER_CODE varchar2(255 char),
PGW_ADDRESS varchar2(255 char),
PRICE_PLAN_CODE varchar2(255 char),
PROC_DATE varchar2(255 char),
PROC_HOUR varchar2(255 char),
RADIO_TYPE varchar2(255 char),
RATE_CODE varchar2(255 char),
RECORD_ID varchar2(255 char),
RECORD_STATUS varchar2(255 char),
RECORD_TYPE varchar2(255 char),
ROAMING_TYPE varchar2(255 char),
SERVED_MSRN varchar2(255 char),
SERVICE_ID varchar2(255 char),
SERVICE_PARTNER varchar2(255 char),
SERVICE_TYPE varchar2(255 char),
SGSN_ADDRESS varchar2(255 char),
SMS_CENTRE varchar2(255 char),
START_DATE_TIME_HOME varchar2(255 char),
START_TIME varchar2(255 char),
SUBSCRIBER_TYPE varchar2(255 char),
TELESERVICE varchar2(255 char),
TEST_FLAG varchar2(255 char),
TON_A varchar2(255 char),
TON_B varchar2(255 char),
TON_C varchar2(255 char),
TRAFFIC_TYPE varchar2(255 char),
TRUNK_IN varchar2(255 char),
TRUNK_OUT varchar2(255 char)
)

select count(*) from ra_t_tmp_occ;


ALTER TABLE RA_T_TMP_MMG ADD (
  SOURCE_FILE VARCHAR2(255 CHAR),
  SOURCE_DIR  VARCHAR2(255 CHAR),
  LOAD_TS     VARCHAR2(50 CHAR)
);


ALTER TABLE RA_T_TMP_MMG ADD (LOAD_TS TIMESTAMP);




DESC RA_T_TMP_OCC;


ALTER TABLE RA_T_TMP_OCC ADD (
  SOURCE_FILE VARCHAR2(255 CHAR),
  SOURCE_DIR  VARCHAR2(255 CHAR),
  LOAD_TS     TIMESTAMP
);


ALTER TABLE RA_T_TMP_OCC ADD (LOAD_TS VARCHAR2(50 CHAR));



-- DEATAILED TABLES


  CREATE TABLE Ra_T_MMG_CDR_DET
   (	"NE" VARCHAR2(50 CHAR), 
	"FILENAME" VARCHAR2(100 CHAR), 
	"A_MSISDN" VARCHAR2(50 CHAR), 
	"B_MSISDN" VARCHAR2(50 CHAR), 
	"START_DATE" DATE, 
	"START_HOUR" NUMBER(2,0), 
	"EVENT_TYPE" VARCHAR2(50 CHAR), 
	"EVENT_TYPE_ORIG" VARCHAR2(50 CHAR), 
	"CALL_TYPE" VARCHAR2(50 CHAR), 
	"EVENT_STATUS" VARCHAR2(50 CHAR), 
	"FILTER_CODE" VARCHAR2(50 CHAR), 
	"SUBSCRIBER_TYPE" VARCHAR2(50 CHAR), 
	"TRAFFIC_TYPE" VARCHAR2(50 CHAR), 
	"SERVICE_TYPE" VARCHAR2(50 CHAR), 
	"PORTABILITY_FLAG" VARCHAR2(50 CHAR), 
	"SOURCE_USAGE" VARCHAR2(50 CHAR), 
	"CHARGING_TYPE" VARCHAR2(50 CHAR), 
	"ORIG_START_TIME" VARCHAR2(50 CHAR), 
	"RECORD_TYPE" VARCHAR2(50 CHAR), 
	"FLEX1" VARCHAR2(50 CHAR), 
	"FLEX2" VARCHAR2(50 CHAR), 
	"FLEX3" VARCHAR2(50 CHAR)
   ) ;



CREATE TABLE RA_T_OCC_CDR_DETAIL
   (	"DATASOURCE" VARCHAR2(20 CHAR) NOT NULL ENABLE, 
	"A_MSISDN" VARCHAR2(200 CHAR) NOT NULL ENABLE, 
	"B_MSISDN" VARCHAR2(200 CHAR), 
	"START_DATE" DATE NOT NULL ENABLE, 
	"START_HOUR" NUMBER(2,0), 
	"APN" VARCHAR2(50 CHAR) NOT NULL ENABLE, 
	"CALL_TYPE" VARCHAR2(20 CHAR) NOT NULL ENABLE, 
	"EVENT_TYPE" VARCHAR2(20 CHAR) NOT NULL ENABLE, 
	"CHARGING_ID" VARCHAR2(40 CHAR) NOT NULL ENABLE, 
	"SERVICE_ID" VARCHAR2(40 CHAR) NOT NULL ENABLE, 
	"SUBSCRIBER_TYPE" VARCHAR2(30 CHAR) NOT NULL ENABLE, 
	"ROAMING_TYPE" VARCHAR2(10 CHAR) NOT NULL ENABLE, 
	"PARTNER" VARCHAR2(20 CHAR) NOT NULL ENABLE, 
	"EVENT_COUNT" NUMBER(30,0), 
	"DATA_VOLUME" NUMBER(30,5), 
	"EVENT_DURATION" NUMBER(30,0), 
	"CHARGE_AMOUNT" NUMBER(20,5), 
	"FILTER_CODE" VARCHAR2(20 CHAR) NOT NULL ENABLE, 
	"KEYWORD" VARCHAR2(100 CHAR) DEFAULT '_N', 
	"ORIG_START_TIME" VARCHAR2(70 CHAR), 
	"DA_AMOUNT_CALC" NUMBER(20,5), 
	"MA_AMNT_CALC" NUMBER(20,5), 
	"FLEX_FLD1" VARCHAR2(100 CHAR) NOT NULL ENABLE, 
	"FLEX_FLD2" VARCHAR2(100 CHAR) NOT NULL ENABLE, 
	"FLEX_FLD3" VARCHAR2(100 CHAR) NOT NULL ENABLE
   );
   
   select * from RA_T_OCC_CDR_DETAIL;
   select * from Ra_T_MMG_CDR_DET;
   select * from LOAD_AUDIT;
   
   
   delete from ra_t_tmp_occ;
   delete from ra_t_tmp_mmg
   delete from LOAD_AUDIT;


DELETE FROM LOAD_AUDIT WHERE STATUS = 'SUCCESS';


delete FROM LOAD_AUDIT 
WHERE STATUS = 'SUCCESS' 
AND FILE_NAME IN (
'bde3aa88-c81c-47bd-ac0c-dd82dae4fb3e.csv',
'cf49ef94-c291-42cc-88ae-d6e33b81bcf2.csv',
'e9129c35-7609-4f09-8c44-2e18a175618b.csv',
'f1b995b4-0cba-4532-a533-cc5764366bb6.csv',
'99631dc7-08c5-4197-940f-2fabff94a937.csv',
'99bbe3c3-8541-4c69-a0b5-08f93383f317.csv',
'99dce77f-1063-453f-b8bf-988639ab3bb5.csv',
'9e3c1732-200a-44c7-8027-9a84f7e71dfc.csv',
'9f8f5bc5-3c1d-4929-b000-fe85e69f3ab8.csv',
'a1ff0efd-cd24-465f-bbc0-2bd61add9794.csv',
'a28ac17f-ab49-4e52-82f5-2a97d5328b63.csv',
'a3c546d7-a700-4924-9e07-b8e27da8c12c.csv',
'a5566a0e-7b52-462f-b3bb-a0c54fb329a1.csv',
'a634e854-658c-473f-9bd6-992734adb82b.csv',
'a79a045b-162a-4ec6-9723-30bec181cddf.csv',
'aab615b8-29c8-47fd-9f7d-a01e1ef0d8c0.csv',
'ab796ef6-9031-485f-aa4b-6f50b70b3816.csv',
'ace07fa2-3852-4482-be18-a36f9626c321.csv',
'ae5c49ce-b438-475a-8688-9a891a9cf5fa.csv',
'b0788e4c-c8ca-4406-91e2-928c0f630028.csv',
'b3c83ebc-d6c3-4c22-b28d-093232d563d4.csv',
'b558b363-fe78-4116-a277-14bfa7d01d99.csv',
'b63f22f1-2b3e-46b6-a981-7a4d3afcf514.csv',
'ba47ed66-df77-4868-8be0-9ebcc25b8ee1.csv',
'bb15d1fb-80f8-404a-905e-766b1ead5f2d.csv',
'bc22fbfa-e085-4a68-85d3-4062c8114090.csv',
'bcb0eb63-49ff-4be8-a0b2-75553bfbc3cb.csv',
'bd1e25b9-5edf-4680-82c1-7de82355ffe4.csv',
'bd9f3f51-6b97-45c5-a2b5-7c88b0b1451e.csv',
'be100643-c128-4ef5-9002-db4415264307.csv',
'be1adb7c-d375-48a0-9680-f92db984e5d7.csv',
'bf0076d2-dd67-4f0d-b101-741175f79611.csv',
'bf409807-bfaf-430d-b09e-07fe6b2e9231.csv'
);




SELECT SOURCE_DIR, FILE_NAME, FILE_SIZE, STATUS, LOAD_TS
FROM LOAD_AUDIT
WHERE STATUS = 'SUCCESS'
ORDER BY LOAD_TS DESC;

-- مثال: إعادة معالجة ملف معيّن
DELETE FROM LOAD_AUDIT
WHERE SOURCE_DIR = 'OCC'
  AND FILE_NAME in ('bde3aa88-c81c-47bd-ac0c-dd82dae4fb3e.csv',
'cf49ef94-c291-42cc-88ae-d6e33b81bcf2.csv',
'e9129c35-7609-4f09-8c44-2e18a175618b.csv',
'f1b995b4-0cba-4532-a533-cc5764366bb6.csv',
'99631dc7-08c5-4197-940f-2fabff94a937.csv',
'99bbe3c3-8541-4c69-a0b5-08f93383f317.csv',
'99dce77f-1063-453f-b8bf-988639ab3bb5.csv',
'9e3c1732-200a-44c7-8027-9a84f7e71dfc.csv',
'9f8f5bc5-3c1d-4929-b000-fe85e69f3ab8.csv',
'a1ff0efd-cd24-465f-bbc0-2bd61add9794.csv',
'a28ac17f-ab49-4e52-82f5-2a97d5328b63.csv',
'a3c546d7-a700-4924-9e07-b8e27da8c12c.csv',
'a5566a0e-7b52-462f-b3bb-a0c54fb329a1.csv',
'a634e854-658c-473f-9bd6-992734adb82b.csv',
'a79a045b-162a-4ec6-9723-30bec181cddf.csv',
'aab615b8-29c8-47fd-9f7d-a01e1ef0d8c0.csv',
'ab796ef6-9031-485f-aa4b-6f50b70b3816.csv',
'ace07fa2-3852-4482-be18-a36f9626c321.csv',
'ae5c49ce-b438-475a-8688-9a891a9cf5fa.csv',
'b0788e4c-c8ca-4406-91e2-928c0f630028.csv',
'b3c83ebc-d6c3-4c22-b28d-093232d563d4.csv',
'b558b363-fe78-4116-a277-14bfa7d01d99.csv',
'b63f22f1-2b3e-46b6-a981-7a4d3afcf514.csv',
'ba47ed66-df77-4868-8be0-9ebcc25b8ee1.csv',
'bb15d1fb-80f8-404a-905e-766b1ead5f2d.csv',
'bc22fbfa-e085-4a68-85d3-4062c8114090.csv',
'bcb0eb63-49ff-4be8-a0b2-75553bfbc3cb.csv',
'bd1e25b9-5edf-4680-82c1-7de82355ffe4.csv',
'bd9f3f51-6b97-45c5-a2b5-7c88b0b1451e.csv',
'be100643-c128-4ef5-9002-db4415264307.csv',
'be1adb7c-d375-48a0-9680-f92db984e5d7.csv',
'bf0076d2-dd67-4f0d-b101-741175f79611.csv',
'bf409807-bfaf-430d-b09e-07fe6b2e9231.csv')
  AND STATUS = 'SUCCESS';

COMMIT;





-- One-time Oracle tuning for faster CDR loading.
-- Run as the same schema used by Laravel (DB_USERNAME).

-- 1) Speed up cleanup/transform filters on TMP by SOURCE_FILE/SOURCE_DIR
BEGIN
    EXECUTE IMMEDIATE 'CREATE INDEX IDX_TMP_OCC_FILE_DIR ON RA_T_TMP_OCC (SOURCE_FILE, SOURCE_DIR)';
EXCEPTION
    WHEN OTHERS THEN
        IF SQLCODE != -955 THEN RAISE; END IF; -- ORA-00955: name already used
END;
/

BEGIN
    EXECUTE IMMEDIATE 'CREATE INDEX IDX_TMP_MMG_FILE_DIR ON RA_T_TMP_MMG (SOURCE_FILE, SOURCE_DIR)';
EXCEPTION
    WHEN OTHERS THEN
        IF SQLCODE != -955 THEN RAISE; END IF;
END;
/

-- 2) Speed up duplicate/SUCCESS checks on LOAD_AUDIT
BEGIN
    EXECUTE IMMEDIATE 'CREATE INDEX IDX_LOAD_AUDIT_DUPCHECK ON LOAD_AUDIT (SOURCE_DIR, FILE_NAME, FILE_SIZE, STATUS)';
EXCEPTION
    WHEN OTHERS THEN
        IF SQLCODE != -955 THEN RAISE; END IF;
END;
/

-- 3) Refresh optimizer stats after index creation
BEGIN
    DBMS_STATS.GATHER_TABLE_STATS(ownname => USER, tabname => 'RA_T_TMP_OCC', cascade => TRUE);
    DBMS_STATS.GATHER_TABLE_STATS(ownname => USER, tabname => 'RA_T_TMP_MMG', cascade => TRUE);
    DBMS_STATS.GATHER_TABLE_STATS(ownname => USER, tabname => 'LOAD_AUDIT', cascade => TRUE);
END;
/

CREATE TABLE "Request"(
    "request_id" SERIAL PRIMARY KEY,
    "equipment_id" INT NOT NULL REFERENCES "Equipment"("equipment_id"),
    "problem_description" VARCHAR(300) NOT NULL,
    "category" VARCHAR(32) NOT NULL CHECK("category" IN('Electrical','Mechanical','Hydraulic','Other')),
    "priority" VARCHAR(32) NOT NULL CHECK("priority" IN ('Low','Medium','High')),
    "status" VARCHAR(32) NOT NULL CHECK("status" IN ('Open','In Progress','Completed'))
    )

SELECT * FROM "Request";

INSERT INTO "Request" ("equipment_id", "problem_description", "category", "priority", "status")
VALUES
    ('999','Hydraulic leak in the arm','Hydraulic','High','Open');

INSERT INTO "Request" ("equipment_id", "problem_description", "category", "priority", "status")
VALUES
    ('1','Hydraulic leak in the arm','Hydraulic','URGENT','Open');

INSERT INTO "Request" ("equipment_id", "problem_description", "category", "priority", "status")
VALUES
    ('1','Hydraulic leak in the arm','Hydraulic','High','Pending Approval');

INSERT INTO "Request" ("equipment_id", "problem_description", "category", "priority", "status")
VALUES
    (1,'Hydraulic leak in the arm','Hydraulic','High','Open'),
    (2,'Engine overheating','Mechanical','Medium','In Progress'),
    (3,'Electrical short circuit','Electrical','High','Open'),
    (4,'Hydraulic fluid replacement','Hydraulic','Low','In Progress'),
    (5,'Routine maintenance check','Other','Medium','Open');

SELECT * FROM "Request";

UPDATE "Request"
SET "priority" = 'Medium'
WHERE "request_id" = 4;

SELECT * FROM "Request"
WHERE "request_id" = 4;

SELECT * FROM "Request"
WHERE "priority" = 'Low';

UPDATE "Request"
SET "priority" = 'Medium'
WHERE "priority" = 'Low';

SELECT * FROM "Request";

SELECT *
FROM "Request"
WHERE "status" = 'Open' AND "priority" = 'High';

UPDATE "Request"
SET "status" = 'In Progress'
WHERE "status" = 'Open' AND "priority" = 'High';

SELECT * FROM "Request"
WHERE "status" = 'In Progress' AND "priority" = 'High';

SELECT * FROM "Request"
WHERE "status" = 'Open' OR "priority" = 'High';

SELECT COUNT("request_id") FROM "Request";

SELECT MAX("request_id") FROM "Request";

SELECT MIN("request_id") FROM "Request";

SELECT AVG("request_id") FROM "Request";

SELECT COUNT("status")
FROM "Request"
WHERE "status" = 'Open';


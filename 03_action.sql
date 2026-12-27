CREATE TABLE "Action"(
    "action_id" SERIAL PRIMARY KEY,
    "request_id" INT NOT NULL REFERENCES "Request"("request_id"),
    "technician_name" VARCHAR(32) NOT NULL,
    "action_description" VARCHAR(225) NOT NULL,
    "action_date" TIMESTAMP NOT NULL
);

SELECT * FROM "Action";

INSERT INTO "Action" ("request_id", "technician_name", "action_description", "action_date")
VALUES
    (1,'John Doe','Replaced hydraulic hose', CURRENT_TIMESTAMP),
    (2,'Jane Smith','Adjusted engine timing', CURRENT_TIMESTAMP),
    (3,'Mike Johnson','Replaced electrical wiring', CURRENT_TIMESTAMP),
    (4,'Emily Davis','Refilled hydraulic fluid and tested system', CURRENT_TIMESTAMP);

SELECT e."name",r."request_id",r."problem_description",a."technician_name", a."action_description"
FROM "Equipment"as e
INNER JOIN "Request" AS r
ON r."equipment_id" = e."equipment_id"
INNER JOIN "Action" AS a
ON a."request_id" = r."request_id";

SELECT e."name"
FROM "Equipment" AS e
INNER JOIN "Request" AS r
ON r."equipment_id" = e."equipment_id"
GROUP BY e."equipment_id"
HAVING COUNT(*)>3;
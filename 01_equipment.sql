-- 1. Create Equipment table
    CREATE TABLE "Equipment"(
        "equipment_id" SERIAL PRIMARY KEY,
        "name" VARCHAR(32) ,
        "model" VARCHAR(32) ,
        "location" VARCHAR(32),
        "operational_status" VARCHAR(32) 
    )
-- 2. Add NOT NULL constraints
    ALTER TABLE "Equipment"
    ALTER COLUMN "name" SET NOT NULL;

    ALTER TABLE "Equipment"
    ALTER COLUMN "model" SET NOT NULL;

    ALTER TABLE "Equipment"
    ALTER COLUMN "location" SET NOT NULL;

    ALTER TABLE "Equipment"
    ALTER COLUMN "operational_status" SET NOT NULL;

-- 3. Add CHECK constraint
    ALTER TABLE "Equipment"
    ADD CONSTRAINT "operational_status"
    CHECK ("operational_status" IN ('Operational', 'Under Maintenance', 'Out of Order'))

-- 4. Insert sample data
    INSERT INTO "Equipment" ("name", "model", "location", "operational_status")
    VALUES
        ('Excavator', 'CAT 320', 'Site A', 'Operational'),
        ('Bulldozer', 'Komatsu D85', 'Site B', 'Under Maintenance'),
        ('Crane', 'Liebherr LTM 1100', 'Site C', 'Out of Order'),
        ('Forklift', 'Toyota 8FGCU25', 'Warehouse 1', 'Operational'),
        ('Generator', 'Honda EU2200i', 'Site D', 'Operational');

-- 5. Retrieve equipment records
    SELECT * FROM "Equipment";

-- 6. Test constraints
    INSERT INTO "Equipment" ("name", "model", "location", "operational_status")
    VALUES
        ('Water Canon', 'Kamaz 5388', 'Site E', 'Broken'); -- This should fail due to CHECK constraint

    UPDATE "Equipment"
    SET "operational_status" = 'Under Maintenance'
    WHERE "equipment_id" = 1;

    SELECT * FROM "Equipment";

    UPDATE "Equipment"
    SET "operational_status" = 'Under Maintenance'
    WHERE "operational_status" = 'Operational';
    
    SELECT * FROM "Equipment";

    SELECT * FROM "Equipment"
    WHERE "operational_status" = 'Operational';

    SELECT * FROM "Equipment"
    WHERE "operational_status" = 'Under Maintenance';

    UPDATE "Equipment"
    SET "operational_status" = 'Under Maintenance'
    WHERE "operational_status" = 'Operational';

    SELECT * FROM "Equipment";






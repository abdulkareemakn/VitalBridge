CREATE TABLE IF NOT EXISTS area (
    area_id serial PRIMARY KEY NOT NULL,
    name varchar(100) NOT NULL
);

CREATE TABLE IF NOT EXISTS donor (
    donor_id serial PRIMARY KEY NOT NULL,
    name varchar(100) NOT NULL,
    blood_type varchar(5) NOT NULL,
    cnic varchar(20) NOT NULL UNIQUE,
    age int NOT NULL,
    gender varchar(10) NOT NULL,
    phone_number varchar(15) NOT NULL UNIQUE,
    area_id int NOT NULL,
    FOREIGN KEY (area_id) REFERENCES area(area_id)
);

CREATE TABLE IF NOT EXISTS recipient (
    recipient_id serial PRIMARY KEY NOT NULL,
    name varchar(100) NOT NULL,
    blood_type varchar(5) NOT NULL,
    cnic varchar(20) NOT NULL UNIQUE,
    age int NOT NULL,
    gender varchar(10) NOT NULL,
    phone_number varchar(15) NOT NULL UNIQUE,
    area_id int NOT NULL,
    FOREIGN KEY (area_id) REFERENCES area(area_id)
);

CREATE TABLE IF NOT EXISTS blood_request (
    request_id serial PRIMARY KEY NOT NULL,
    recipient_id int NOT NULL,
    blood_type varchar(5) NOT NULL,
    date_requested date NOT NULL,
    urgency varchar(20) NOT NULL,
    units int NOT NULL,
    status varchar(20) NOT NULL,
    FOREIGN KEY (recipient_id) REFERENCES recipient (recipient_id)
);

CREATE TABLE IF NOT EXISTS donation (
    donation_id serial PRIMARY KEY NOT NULL,
    donor_id int NOT NULL,
    request_id int NOT NULL,
    date_donated date NOT NULL,
    units int NOT NULL,
    status varchar(20) NOT NULL,
    FOREIGN KEY (donor_id) REFERENCES donor (donor_id)
);

CREATE TABLE IF NOT EXISTS blood_camp (
    camp_id serial PRIMARY KEY NOT NULL,
    name varchar(100) NOT NULL,
    date date NOT NULL,
    area_id int NOT NULL,
    -- total capacity of blood collected
    FOREIGN KEY (area_id) REFERENCES area(area_id)
);

-- CREATE TABLE IF NOT EXISTS volunteer (
--     volunteer_id serial PRIMARY KEY NOT NULL,
--     name varchar(100) NOT NULL,
--     supervisor_id int NOT NULL,
--     FOREIGN KEY (supervisor_id) REFERENCES volunteer (volunteer_id)
-- );
-- CREATE TABLE IF NOT EXISTS participation (
--     volunteer_id serial PRIMARY KEY NOT NULL,
--     camp_id int NOT NULL,
--     date date NOT NULL
-- );

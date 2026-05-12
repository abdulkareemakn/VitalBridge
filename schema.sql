IF OBJECT_ID('area', 'U') IS NULL
BEGIN
    CREATE TABLE area (
        area_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        name varchar(100) NOT NULL
    );
END;

IF OBJECT_ID('staff', 'U') IS NULL
BEGIN
    CREATE TABLE staff (
        staff_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        name varchar(100) NOT NULL,
        designation varchar(50) NOT NULL,
        phone_number varchar(15) NOT NULL UNIQUE
    );
END;

IF OBJECT_ID('donor', 'U') IS NULL
BEGIN
    CREATE TABLE donor (
        donor_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        name varchar(100) NOT NULL,
        blood_type varchar(5) NOT NULL,
        cnic varchar(20) NOT NULL UNIQUE,
        age int NOT NULL,
        gender varchar(10) NOT NULL,
        phone_number varchar(15) NOT NULL UNIQUE,
        area_id int NOT NULL,
        FOREIGN KEY (area_id) REFERENCES area(area_id)
    );
END;

IF OBJECT_ID('recipient', 'U') IS NULL
BEGIN
    CREATE TABLE recipient (
        recipient_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        name varchar(100) NOT NULL,
        blood_type varchar(5) NOT NULL,
        cnic varchar(20) NOT NULL UNIQUE,
        age int NOT NULL,
        gender varchar(10) NOT NULL,
        phone_number varchar(15) NOT NULL UNIQUE,
        area_id int NOT NULL,
        FOREIGN KEY (area_id) REFERENCES area(area_id)
    );
END;

IF OBJECT_ID('blood_request', 'U') IS NULL
BEGIN
    CREATE TABLE blood_request (
        request_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        recipient_id int NOT NULL,
        blood_type varchar(5) NOT NULL,
        date_requested date NOT NULL,
        urgency varchar(20) NOT NULL,
        units int NOT NULL,
        status varchar(20) NOT NULL,
        FOREIGN KEY (recipient_id) REFERENCES recipient (recipient_id)
    );
END;

IF OBJECT_ID('blood_camp', 'U') IS NULL
BEGIN
    CREATE TABLE blood_camp (
        camp_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        name varchar(100) NOT NULL,
        date date NOT NULL,
        area_id int NOT NULL,
        manager_id int NOT NULL,
        FOREIGN KEY (area_id) REFERENCES area(area_id),
        FOREIGN KEY (manager_id) REFERENCES staff(staff_id)
    );
END;

IF OBJECT_ID('donation', 'U') IS NULL
BEGIN
    CREATE TABLE donation (
        donation_id int IDENTITY(1,1) PRIMARY KEY NOT NULL,
        donor_id int NOT NULL,
        request_id int,
        camp_id int,
        donation_source varchar(10) NOT NULL,
        date_donated date NOT NULL,
        units int NOT NULL,
        status varchar(20) NOT NULL,
        FOREIGN KEY (donor_id) REFERENCES donor (donor_id),
        FOREIGN KEY (request_id) REFERENCES blood_request (request_id),
        FOREIGN KEY (camp_id) REFERENCES blood_camp (camp_id)
    );
END;

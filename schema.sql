IF OBJECT_ID(N'dbo.area', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.area (
        area_id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        city VARCHAR(100) NOT NULL,
        province VARCHAR(50) NOT NULL CHECK (province IN ('Punjab', 'Sindh', 'Khyber Pakhtunkhwa', 'Balochistan', 'Gilgit-Baltistan', 'Azad Jammu & Kashmir', 'Islamabad Capital Territory'))
    );
END;
GO

IF OBJECT_ID(N'dbo.staff', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.staff (
        staff_id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        designation VARCHAR(50) NOT NULL,
        phone_number VARCHAR(15) NOT NULL UNIQUE
    );
END;
GO

IF OBJECT_ID(N'dbo.donor', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.donor (
        donor_id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        blood_type VARCHAR(5) NOT NULL CHECK (blood_type IN ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-')),
        cnic CHAR(13) NOT NULL UNIQUE,
        date_of_birth DATE NOT NULL,
        gender VARCHAR(10) NOT NULL CHECK (gender IN ('Male', 'Female', 'Other')),
        phone_number VARCHAR(15) NOT NULL UNIQUE,
        area_id INT NOT NULL REFERENCES dbo.area(area_id)
    );
END;
GO

IF OBJECT_ID(N'dbo.recipient', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.recipient (
        recipient_id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        blood_type VARCHAR(5) NOT NULL CHECK (blood_type IN ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-')),
        cnic CHAR(13) NOT NULL UNIQUE,
        date_of_birth DATE NOT NULL,
        gender VARCHAR(10) NOT NULL CHECK (gender IN ('Male', 'Female', 'Other')),
        phone_number VARCHAR(15) NOT NULL UNIQUE,
        area_id INT NOT NULL REFERENCES dbo.area(area_id)
    );
END;
GO

IF OBJECT_ID(N'dbo.blood_request', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.blood_request (
        request_id INT IDENTITY(1,1) PRIMARY KEY,
        recipient_id INT NOT NULL REFERENCES dbo.recipient(recipient_id),
        date_requested DATE NOT NULL,
        urgency VARCHAR(20) NOT NULL CHECK (urgency IN ('Normal', 'Urgent', 'Critical')),
        units INT NOT NULL,
        status VARCHAR(20) NOT NULL CHECK (status IN ('Pending', 'Fulfilled', 'Cancelled'))
    );
END;
GO

IF OBJECT_ID(N'dbo.blood_camp', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.blood_camp (
        camp_id INT IDENTITY(1,1) PRIMARY KEY,
        name VARCHAR(100) NOT NULL,
        date DATE NOT NULL,
        area_id INT NOT NULL REFERENCES dbo.area(area_id),
        manager_id INT NOT NULL REFERENCES dbo.staff(staff_id)
    );
END;
GO

IF OBJECT_ID(N'dbo.donation', N'U') IS NULL
BEGIN
    CREATE TABLE dbo.donation (
        donation_id INT IDENTITY(1,1) PRIMARY KEY,
        donor_id INT NOT NULL REFERENCES dbo.donor(donor_id),
        blood_type VARCHAR(5) NOT NULL CHECK (blood_type IN ('A+', 'A-', 'B+', 'B-', 'AB+', 'AB-', 'O+', 'O-')),
        request_id INT NULL REFERENCES dbo.blood_request(request_id),
        camp_id INT NULL REFERENCES dbo.blood_camp(camp_id),
        donation_source VARCHAR(10) NOT NULL CHECK (donation_source IN ('Camp', 'Request')),
        status VARCHAR(20) NOT NULL CHECK (status IN ('Completed', 'Pending', 'Cancelled')),
        date_donated DATE NOT NULL,
        units INT NOT NULL,
        CONSTRAINT chk_donation_source CHECK ((donation_source = 'Camp' AND camp_id IS NOT NULL AND request_id IS NULL) OR (donation_source = 'Request' AND request_id IS NOT NULL AND camp_id IS NULL))
    );
END;
GO

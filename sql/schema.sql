CREATE DATABASE IF NOT EXISTS french_motor_insurance;
USE french_motor_insurance;

DROP TABLE IF EXISTS claims;
DROP TABLE IF EXISTS policies;

CREATE TABLE policies (
    id_pol INT PRIMARY KEY,
    claim_nb INT NOT NULL,
    exposure DOUBLE NOT NULL,
    area VARCHAR(5) NOT NULL,
    veh_power INT NOT NULL,
    veh_age INT NOT NULL,
    driv_age INT NOT NULL,
    bonus_malus INT NOT NULL,
    veh_brand VARCHAR(10),
    veh_gas VARCHAR(15),
    density INT NOT NULL,
    region VARCHAR(10) NOT NULL
);

CREATE TABLE claims (
    claim_id INT AUTO_INCREMENT PRIMARY KEY,
    id_pol INT NOT NULL,
    claim_amount DECIMAL(12, 2) NOT NULL,
    FOREIGN KEY (id_pol) REFERENCES policies(id_pol) ON DELETE CASCADE
);
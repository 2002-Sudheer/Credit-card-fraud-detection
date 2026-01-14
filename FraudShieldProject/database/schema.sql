create database frauddetect;
CREATE DATABASE IF NOT EXISTS frauddetect;
USE frauddetect;

CREATE TABLE user(
    id INT AUTO_INCREMENT PRIMARY KEY,
    username VARCHAR(100) NOT NULL,
    email VARCHAR(100) UNIQUE NOT NULL,
    password VARCHAR(255) NOT NULL
    );

CREATE TABLE credit_card_transactions (
    transaction_date_time INT,
    merchant_name INT,
    category_of_merchant INT,
    amount INT,
    city INT,
    state INT,
    purchase_latitude INT,
    purchase_longitude INT,
    city_pop INT,
    job INT,
    dob INT,
    transaction_number INT ,
    merch_lat INT
);

use frauddetect;
ALTER TABLE credit_card_transactions
ADD COLUMN prediction FLOAT;


ALTER TABLE credit_card_transactions
MODIFY COLUMN transaction_number BIGINT;
ALTER TABLE credit_card_transactions
MODIFY COLUMN prediction VARCHAR(20);

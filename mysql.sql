CREATE TABLE state (
    sta_id INT PRIMARY KEY,
    sta_uf CHAR(2) NOT NULL,
    sta_name VARCHAR(100) NOT NULL,
    sta_region_code CHAR(2),
    sta_region_name VARCHAR(100)
);

CREATE TABLE city (
    cty_code_ibge int NOT NULL,
    cty_name varchar(150) NOT NULL,
    sta_id int NOT NULL,
    PRIMARY KEY (cty_code_ibge),
    CONSTRAINT fk_city_state FOREIGN KEY (sta_id) REFERENCES state (sta_id) ON DELETE CASCADE ON UPDATE CASCADE
);
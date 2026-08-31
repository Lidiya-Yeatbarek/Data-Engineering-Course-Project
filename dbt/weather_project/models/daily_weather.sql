SELECT
    DATE,
    NAME AS city,
    TEMP AS avg_temperature,

    CASE
        WHEN MAX >= 9999 THEN NULL
        ELSE MAX
    END AS max_temperature,

    CASE
        WHEN MIN <= -9999 THEN NULL
        ELSE MIN
    END AS min_temperature,

    PRCP AS precipitation

FROM weather
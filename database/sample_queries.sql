-- Total patients
SELECT COUNT(*) FROM patients;

-- Average age
SELECT AVG(age) FROM patients;

-- Readmitted patients
SELECT * FROM patients
WHERE readmitted = 'Yes';

-- High risk patients
SELECT *
FROM patients
WHERE risk_score > 0.80;

-- Average treatment cost by condition
SELECT condition,
       AVG(treatment_cost) AS avg_cost
FROM patients
GROUP BY condition;
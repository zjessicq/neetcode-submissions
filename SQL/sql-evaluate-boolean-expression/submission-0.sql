-- Write your query below

SELECT e.left_operand, e.operator, e.right_operand,
    CASE
        WHEN e.operator = '<' AND v1.value < v2.value THEN 'true'
        WHEN e.operator = '>' AND v1.value > v2.value THEN 'true'
        WHEN e.operator = '=' AND v1.value = v2.value THEN 'true'
        ELSE 'false'
    END AS value -- CASE ... END creates new column
FROM expressions e -- e here just shows that expressions = e as short form
JOIN variables v1 ON e.left_operand = v1.name --for each row in expressions, find the row in variables whose name equals this row's left_operand + attach it
JOIN variables v2 ON e.right_operand = v2.name;

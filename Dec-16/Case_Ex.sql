-- Write a query to display ManagerName as for job
-- For CLERK 'Anoop'
-- For SALESMAN 'Shwetha'
-- For MANAGER 'Navin'
-- For ANALYST 'Manoj'
-- For President 'No Manager' 

select empno, ename, job, sal, 
case JOB
   WHEN 'CLERK' THEN 'Anoop'
   WHEN 'SALESMAN' THEN 'Shwetha'
   WHEN 'MANAGER' THEN 'Navin'
   WHEN 'ANALYST' THEN 'Manoj'
   WHEN 'PRESIDENT' THEN 'No Manager'
END 'Reporting'
from Emp;

-- ---------------------------------------

select * from Dept;

-- Write a Query, as For dname field as
 -- For 'ACCOUNTING' HEADoFFICE as 'Hyderabad'
--  For 'RESEARCH' HeadOffice as 'Delhi'
--  For 'SALES' headOffice as 'PUNE'
--  For 'OPERATIONS' headOffice as 'Mumbai'

select Deptno, Dname,
CASE Dname
   WHEN 'ACCOUNTING' THEN 'Hyderabad'
   WHEN 'RESEARCH' THEN 'DELHI'
   WHEN 'SALES' THEN 'PUNE'
   WHEN 'OPERATIONS' THEN 'Mumbai'
END 'HeadOffice'
from Dept;

_____________________________________________

select empno, ename, job,sal,comm from emp;

select empno, ename, job, sal, comm, 
case 
when comm is null then 0 
else comm 
end "commission" from Emp; 

select empno, ename, job, sal, comm, 
case 
when comm is null then 0 
else comm 
end "commission",
case
when comm is NULL THEN SAL
else sal + comm
END 'TakeHome' from Emp; 
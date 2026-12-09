for l in L1 L2 L3 L4 L5 L6 L7 L8a L8b L8c L9; do .venv/Scripts/python clips/make.py $l --final > build/$l.final 2>&1; tail -n1 build/$l.final; done

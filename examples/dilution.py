from labproc import Dilute, Procedure

exp = Procedure(
    [Dilute("pipet_10mL_A", 10, "flask_100mL_A", 100)],
    start_conc=0.1000,
)
result = exp.run()
print(f"{result.mean():.6f} ± {result.std():.6f} mol/L")

for name, spread in exp.biggest_errors():
    print(f"{name}: {spread:.7f}")
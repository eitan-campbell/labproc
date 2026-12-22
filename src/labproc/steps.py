class Dilute:
    def __init__(self, pipet, pipet_mL, flask, flask_mL):
        self.pipet, self.pipet_mL = pipet, pipet_mL
        self.flask, self.flask_mL = flask, flask_mL
        self.equipment = [pipet, flask]

    def apply(self, conc, lab):
        v1 = lab.measure(self.pipet, self.pipet_mL)
        v2 = lab.measure(self.flask, self.flask_mL)
        return conc * v1 / v2
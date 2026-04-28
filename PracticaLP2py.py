class Pasajero:
    def __init__(self, dni, nombre_completo, edad, peso_equipaje, ruta):
        # Usamos los setters para asegurar que se validen los datos al momento de crear el objeto
        # 1) Atributos Privados:
        self.dni = dni
        self.nombre_completo = nombre_completo
        self.edad = edad
        self.peso_equipaje = peso_equipaje
        self.ruta = ruta



    # Properties con validación (Setter y getter):
    # Getter y setter para dni
    @property
    def dni(self):
        return self.__dni

    @dni.setter
    def dni(self, valor):
        if len(valor) != 8 or not valor.isdigit():
            raise ValueError("El DNI debe tener exactamente 8 dígitos numéricos.")
        self.__dni = valor


    # Getter y setter para nombre_completo
    @property
    def nombre_completo(self):
        return self.__nombre_completo

    @nombre_completo.setter
    def nombre_completo(self, valor):
        valor = valor.strip()  # Eliminar espacios al principio y al final
        if len(valor) < 5:
            raise ValueError("El nombre completo debe tener al menos 5 caracteres.")
        self.__nombre_completo = valor.title()  # Capitalizar la primera letra de cada palabra


    # Getter y setter para edad
    @property
    def edad(self):
        return self.__edad

    @edad.setter
    def edad(self, valor):
        if not isinstance(valor, int):
            raise ValueError("La edad debe ser un número entero.")
        if not (0 <= valor <= 90):
            raise ValueError("La edad debe estar entre 0 y 90.")
        self.__edad = valor

    # Getter y setter para peso_equipaje
    @property
    def peso_equipaje(self):
        return self.__peso_equipaje

    @peso_equipaje.setter
    def peso_equipaje(self, valor):
        if not (0 <= valor <= 25):
            raise ValueError("El peso del equipaje debe estar entre 0 y 25 kg.")
        self.__peso_equipaje = valor

    # Getter y setter para ruta
    @property
    def ruta(self):
        return self.__ruta

    @ruta.setter
    def ruta(self, valor):
        rutas_validas = ["Iquitos-Nauta", "Iquitos-Yurimaguas", "Iquitos-Pucallpa", "Iquitos-Sta. Rosa"]
        if valor not in rutas_validas:
            raise ValueError(f"La ruta debe ser una de las siguientes: {', '.join(rutas_validas)}.")
        self.__ruta = valor

    # Properties calculadas:
    # Propiedad calculada categoria_edad
    @property
    def categoria_edad(self):
        if self.edad < 12:
            return "Niño"
        elif 12 <= self.edad <= 17:
            return "Adolescente"
        elif 18 <= self.edad <= 59:
            return "Adulto"
        else:
            return "Adulto mayor"

    # Propiedad calculada tarifa_base
    @property
    def tarifa_base(self):
        tarifas = {
            "Iquitos-Nauta": 25,
            "Iquitos-Sta. Rosa": 80,
            "Iquitos-Yurimaguas": 120,
            "Iquitos-Pucallpa": 180
        }
        return tarifas.get(self.ruta, 0)

    # Propiedad calculada recargo_equipaje
    @property
    def recargo_equipaje(self):
        if self.peso_equipaje > 15:
            return (self.peso_equipaje - 15) * 2  # S/. 2 por cada kg extra
        return 0

    # Propiedad calculada tarifa_total
    @property
    def tarifa_total(self):
        tarifa_total = self.tarifa_base + self.recargo_equipaje
        if self.categoria_edad in ["Niño", "Adulto mayor"]:
            tarifa_total -= self.tarifa_base * 0.5  # 50% de descuento sobre tarifa base
        return tarifa_total

    # Método __str__ para mostrar la boleta del pasajero
    def __str__(self):
        return (f"Boleta de Pasajero:\n"
                f"DNI: {self.dni}\n"
                f"Nombre Completo: {self.nombre_completo}\n"
                f"Edad: {self.edad} ({self.categoria_edad})\n"
                f"Peso Equipaje: {self.peso_equipaje} kg\n"
                f"Ruta: {self.ruta}\n"
                f"Tarifa Base: S/. {self.tarifa_base}\n"
                f"Recargo por Equipaje: S/. {self.recargo_equipaje}\n"
                f"Tarifa Total: S/. {self.tarifa_total:.2f}")


#
try:
    pasajero = Pasajero(dni="76233094", nombre_completo=" santiago laulate", edad=22, peso_equipaje=25, ruta="Iquitos-Yurimaguas")
    print(pasajero)
except ValueError as x:
    print(x)

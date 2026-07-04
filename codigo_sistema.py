# -*- coding: utf-8 -*-
"""
Módulo del Sistema Web del Club de Corredores VeloRaptors.
Contiene la lógica de negocio extendida para la Actividad 3 (M3).
"""

class Carrera:
    def __init__(self, id_carrera, nombre, lugar, fecha, telefonos, mail, distancia, costo, foto_propaganda, numero_sponsor, kit):
        self.id_carrera = id_carrera
        self.nombre = nombre
        self.lugar = lugar
        self.fecha = fecha
        self.telefonos = telefonos
        self.mail = mail
        self.distancia = distancia  # Lista de valores (1k, 3k, 5k, 10k, 15k, 21k, 30k, 42k)
        self.costo = costo          # Decimal entre 1500 y 99999999
        self.foto_propaganda = foto_propaganda
        self.numero_sponsor = numero_sponsor
        self.kit = kit

class Corredor:
    def __init__(self, email, password, nombre, apellido, fecha_nacimiento, edad, tipo_doc, num_doc, nacionalidad, provincia, pais_residencia, genero, codigo_postal, telefono, contacto_emergencia_nombre, contacto_emergencia_celular):
        self.email = email
        self.password = password
        self.nombre = nombre
        self.apellido = apellido
        self.fecha_nacimiento = fecha_nacimiento
        self.edad = edad
        self.tipo_doc = tipo_doc
        self.num_doc = num_doc
        self.nacionalidad = nacionalidad
        self.provincia = provincia
        self.pais_residencia = pais_residencia
        self.genero = genero
        self.codigo_postal = codigo_postal
        self.telefono = telefono
        self.contacto_emergencia_nombre = contacto_emergencia_nombre
        self.contacto_emergencia_celular = contacto_emergencia_celular
        self.activo = True

class SistemaVeloRaptors:
    def __init__(self):
        self.usuarios = {}       # Llave: email, Valor: objeto Corredor
        self.carreras = {}       # Llave: id_carrera, Valor: objeto Carrera
        self.inscripciones = {}  # Llave: (email, id_carrera), Valor: Estado de Pago
        self.banners = []        

    # --- MÓDULO DE CORREDORES COMPLETO (HU 2) ---
    def registrar_corredor(self, email, password, nombre, apellido, fecha_nacimiento, edad, tipo_doc, num_doc, nacionalidad, provincia, pais_residencia, genero, codigo_postal, telefono, contacto_emergencia_nombre, contacto_emergencia_celular):
        if not email or "@" not in email:
            return "Email inválido"
        if len(password) < 6 or len(password) > 20:
            return "Contraseña fuera de rango permitido"
        if email in self.usuarios:
            return "El corredor ya existe"
        
        # Validación de rango de edad perimetral (18 a 79 años)
        try:
            edad_int = int(edad)
            if edad_int < 18 or edad_int >= 80:
                return "Edad fuera del rango permitido"
        except (ValueError, TypeError):
            return "Edad debe ser un parámetro numérico válido"
            
        nuevo_corredor = Corredor(
            email, password, nombre, apellido, fecha_nacimiento, edad_int,
            tipo_doc, num_doc, nacionalidad, provincia, pais_residencia,
            genero, codigo_postal, telefono, contacto_emergencia_nombre, contacto_emergencia_celular
        )
        self.usuarios[email] = nuevo_corredor
        return "Registro exitoso"

    def login_corredor(self, email, password):
        if email in self.usuarios:
            user = self.usuarios[email]
            if user.password == password:
                return True
        return False

    # --- MÓDULO DE CARRERAS CON REGLAS DE COSTO EXTENDIDAS (HU 10) ---
    def cargar_carrera_desde_sistema(self, id_carrera, nombre, lugar, fecha, telefonos, mail, distancia, costo, foto_propaganda, numero_sponsor, kit):
        if id_carrera in self.carreras:
            return "El ID de la carrera ya existe"

        # 1. Validación de No Nulo o Vacío
        if costo is None:
            return "Costo no puede ser nulo"
            
        # 2. Validación de Tipo Numérico
        try:
            costo_decimal = float(costo)
        except (ValueError, TypeError):
            return "Costo debe ser numérico con decimales"
            
        # 3. Validación de No Negativos explicito
        if costo_decimal < 0:
            return "No aceptará valores negativos"
            
        # 4. Validación de Límites comerciales (Mayor a 1500 y hasta 99999999)
        if costo_decimal <= 1500 or costo_decimal > 99999999:
            return "Monto fuera de los límites permitidos (1500 a 99999999)"
            
        nueva_carrera = Carrera(
            id_carrera, nombre, lugar, fecha, telefonos, mail,
            distancia, costo_decimal, foto_propaganda, int(numero_sponsor), kit
        )
        self.carreras[id_carrera] = nueva_carrera
        return "Carrera cargada exitosamente"

    # --- MÓDULO DE INSCRIPCIÓN Y PAGOS ---
    def inscribir_en_carrera_con_pago(self, email, id_carrera, tarjeta_credito):
        if email not in self.usuarios:
            return "Usuario no registrado"
        if id_carrera not in self.carreras:
            return "Carrera no existente"
        if (email, id_carrera) in self.inscripciones:
            return "El corredor ya está inscrito en esta carrera"
        if not tarjeta_credito or len(tarjeta_credito) != 16:
            return "Pago rechazado: Tarjeta inválida"
        
        self.inscripciones[(email, id_carrera)] = "Pagado"
        return "Inscripción exitosa"

    # --- MÓDULO DE SPONSORS / BANNERS ---
    def alta_banner(self, id_banner, sponsor_nombre):
        self.banners.append({"id": id_banner, "sponsor": sponsor_nombre})
        return "Banner agregado"
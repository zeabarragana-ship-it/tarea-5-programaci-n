
# ============================================================
# JUEGO: CAZADOR DE CONTRASEÑAS
# Una aventura en busca de tesoros
#
# OBJETIVO:
# El jugador debe crear una contraseña segura para encontrar
# cofres y conseguir puntos.
#
# REGLAS DE LOS COFRES:
# Común:      +10 puntos (8 a 11 caracteres)
# Raro:       +25 puntos (12 a 15 caracteres)
# Legendario: +50 puntos (16 o más caracteres)
# Maldito:    -20 puntos (contraseña inválida)
# ============================================================


# Importamos tkinter para crear la ventana gráfica.
import tkinter as tk

# Importamos messagebox para mostrar mensajes emergentes.
from tkinter import messagebox

# Importamos string para utilizar letras y números.
import string


# ============================================================
# 1. EXCEPCIONES PERSONALIZADAS
# ============================================================

# Esta excepción se utiliza cuando la longitud es incorrecta.
class LongitudInvalidaError(Exception):
    pass


# Esta excepción se utiliza cuando el jugador no escribe números.
class DatoNoNumericoError(Exception):
    pass


# Esta excepción se utiliza cuando la contraseña no es válida.
class ContrasenaInvalidaError(Exception):
    pass


# ============================================================
# 2. CLASE CONTRASEÑA
# ============================================================

class Contraseña:

    # Definimos las letras mayúsculas permitidas.
    MAYUSCULAS = string.ascii_uppercase

    # Definimos las letras minúsculas permitidas.
    MINUSCULAS = string.ascii_lowercase

    # Definimos los números permitidos.
    NUMEROS = string.digits

    # Definimos los caracteres especiales permitidos.
    ESPECIALES = "¿¡?=)(/¨*+-%&$#!."

    # Unimos todos los caracteres permitidos.
    CARACTERES_PERMITIDOS = (
        MAYUSCULAS + MINUSCULAS + NUMEROS + ESPECIALES
    )

    def __init__(self, longitud, texto):

        # Guardamos la longitud solicitada.
        self.longitud = longitud

        # Guardamos la contraseña escrita por el jugador.
        self.texto = texto

    def validar(self):

        # Comprobamos que la longitud sea de mínimo 8.
        if self.longitud < 8:
            raise LongitudInvalidaError(
                "La longitud mínima debe ser de 8 caracteres."
            )

        # Creamos una lista para guardar los errores encontrados.
        errores = []

        # Comprobamos que exista una letra mayúscula.
        if not any(c in self.MAYUSCULAS for c in self.texto):
            errores.append("Falta una letra mayúscula.")

        # Comprobamos que exista una letra minúscula.
        if not any(c in self.MINUSCULAS for c in self.texto):
            errores.append("Falta una letra minúscula.")

        # Comprobamos que exista al menos un número.
        if not any(c in self.NUMEROS for c in self.texto):
            errores.append("Falta al menos un número.")

        # Comprobamos que exista un carácter especial permitido.
        if not any(c in self.ESPECIALES for c in self.texto):
            errores.append("Falta un carácter especial.")

        # Comprobamos que no existan caracteres repetidos.
        if len(set(self.texto)) != len(self.texto):
            errores.append("La contraseña tiene caracteres repetidos.")

        # Comprobamos que todos los caracteres estén permitidos.
        # Esto también impide utilizar espacios.
        if any(c not in self.CARACTERES_PERMITIDOS for c in self.texto):
            errores.append(
                "Hay caracteres no permitidos o espacios."
            )

        # Si encontramos errores, la contraseña es inválida.
        if errores:
            raise ContrasenaInvalidaError("\n".join(errores))


# ============================================================
# 3. CLASE COFRE
# ============================================================

class Cofre:

    def __init__(self, nombre, puntos, emoji):

        # Guardamos el nombre del cofre.
        self.nombre = nombre

        # Guardamos los puntos que entrega o descuenta.
        self.puntos = puntos

        # Guardamos el símbolo que representa al cofre.
        self.emoji = emoji

    def abrir(self):

        # Devolvemos la puntuación del cofre.
        return self.puntos


# ============================================================
# 4. CLASE HISTORIAL
# ============================================================

class Historial:

    def __init__(self):

        # Creamos una lista vacía para guardar las partidas.
        self.registros = []

    def registrar(self, contraseña, cofre, puntos, resultado):

        # Creamos un registro con la información de la partida.
        registro = {
            "contraseña": contraseña,
            "cofre": cofre,
            "puntos": puntos,
            "resultado": resultado
        }

        # Agregamos el registro a la lista.
        self.registros.append(registro)

    def mostrar(self):

        # Devolvemos todos los registros guardados.
        return self.registros

    def estadisticas(self):

        # Contamos las contraseñas válidas.
        validas = sum(
            1 for r in self.registros
            if r["resultado"] == "Válida"
        )

        # Contamos las contraseñas inválidas.
        invalidas = sum(
            1 for r in self.registros
            if r["resultado"] == "Inválida"
        )

        return validas, invalidas


# ============================================================
# 5. CLASE PRINCIPAL DEL JUEGO
# ============================================================

class JuegoCazador:

    def __init__(self):

        # Inicializamos la puntuación del jugador.
        self.puntaje = 0

        # Contamos las rondas realizadas.
        self.rondas = 0

        # Contamos las contraseñas válidas consecutivas.
        self.racha = 0

        # Creamos el historial de partidas.
        self.historial = Historial()

        # Creamos los cuatro cofres con sus respectivos premios.
        self.cofre_comun = Cofre("Común", 10, "📦")
        self.cofre_raro = Cofre("Raro", 25, "🎁")
        self.cofre_legendario = Cofre("Legendario", 50, "💎")
        self.cofre_maldito = Cofre("Maldito", -20, "☠️")

    def obtener_rango(self):

        # El rango depende de los puntos acumulados.
        if self.puntaje < 0:
            return "Explorador en peligro"

        elif self.puntaje < 50:
            return "Aprendiz"

        elif self.puntaje < 100:
            return "Explorador"

        elif self.puntaje < 200:
            return "Cazador experto"

        else:
            return "Maestro de los tesoros"

    def jugar_ronda(self, longitud, texto):

        # Creamos el objeto contraseña.
        contrasena = Contraseña(longitud, texto)

        # Registramos una nueva ronda.
        self.rondas += 1

        try:

            # Revisamos todas las condiciones de seguridad.
            contrasena.validar()

            # Si la contraseña es válida, el cofre depende
            # de la cantidad de caracteres.
            if longitud <= 11:
                cofre = self.cofre_comun

            elif longitud <= 15:
                cofre = self.cofre_raro

            else:
                cofre = self.cofre_legendario

            # Obtenemos los puntos del cofre.
            puntos = cofre.abrir()

            # Sumamos los puntos al total del jugador.
            self.puntaje += puntos

            # Aumentamos la racha de contraseñas válidas.
            self.racha += 1

            # Guardamos la partida en el historial.
            self.historial.registrar(
                texto, cofre.nombre, puntos, "Válida"
            )

            # Devolvemos el resultado de la partida.
            return {
                "valida": True,
                "cofre": cofre,
                "puntos": puntos,
                "mensaje": "¡Tu contraseña es segura!"
            }

        except ContrasenaInvalidaError as error:

            # Si la contraseña es inválida, aparece el cofre maldito.
            cofre = self.cofre_maldito

            # Descontamos los 20 puntos.
            puntos = cofre.abrir()
            self.puntaje += puntos

            # Reiniciamos la racha de contraseñas válidas.
            self.racha = 0

            # Guardamos el intento en el historial.
            self.historial.registrar(
                texto, cofre.nombre, puntos, "Inválida"
            )

            # Devolvemos el resultado y los motivos del error.
            return {
                "valida": False,
                "cofre": cofre,
                "puntos": puntos,
                "mensaje": str(error)
            }


# ============================================================
# 6. INTERFAZ GRÁFICA DEL JUEGO
# ============================================================

class InterfazJuego:

    def __init__(self, juego):

        # Recibimos el objeto principal del juego.
        self.juego = juego

        # Creamos la ventana principal.
        self.ventana = tk.Tk()

        # Configuramos el título de la ventana.
        self.ventana.title("Cazador de Contraseñas")

        # Definimos el tamaño de la ventana.
        self.ventana.geometry("950x950")

        # Evitamos que la ventana cambie de tamaño.
        self.ventana.resizable(False, False)

        # Definimos los colores de la interfaz.
        self.fondo = "#171329"
        self.panel = "#28203F"
        self.dorado = "#F2C14E"
        self.blanco = "#FFFFFF"
        self.verde = "#70D6A0"
        self.rojo = "#FF6B6B"

        # Aplicamos el color de fondo.
        self.ventana.configure(bg=self.fondo)

        # Construimos los elementos de la ventana.
        self.crear_interfaz()

    def crear_interfaz(self):

        # ----------------------------------------------------
        # ENCABEZADO DEL JUEGO
        # ----------------------------------------------------

        titulo = tk.Label(
            self.ventana,
            text="🏰 CAZADOR DE CONTRASEÑAS 🏰",
            font=("Georgia", 23, "bold"),
            bg=self.fondo,
            fg=self.dorado
        )
        titulo.pack(pady=(15, 3))

        subtitulo = tk.Label(
            self.ventana,
            text="Una aventura en busca de tesoros",
            font=("Georgia", 12, "italic"),
            bg=self.fondo,
            fg=self.blanco
        )
        subtitulo.pack(pady=(0, 10))

        # ----------------------------------------------------
        # PANEL DE REGLAS
        # ----------------------------------------------------

        panel_reglas = tk.Frame(
            self.ventana,
            bg="#35294F",
            padx=15,
            pady=10
        )
        panel_reglas.pack(fill="x", padx=35, pady=7)

        tk.Label(
            panel_reglas,
            text="📜 REGLAS DE LA AVENTURA",
            font=("Arial", 12, "bold"),
            bg="#35294F",
            fg=self.dorado
        ).pack(pady=4)

        tk.Label(
            panel_reglas,
            text=(
                "Tu contraseña debe cumplir estas 6 condiciones:\n"
                "1. Tener mínimo 8 caracteres.\n"
                "2. Incluir una letra MAYÚSCULA.\n"
                "3. Incluir una letra minúscula.\n"
                "4. Incluir al menos un número.\n"
                "5. Incluir un carácter especial permitido.\n"
                "6. No repetir caracteres ni utilizar espacios.\n\n"
                "Caracteres especiales: ¿ ¡ ? = ) ( / ¨ * + - % & $ # ! ."
            ),
            font=("Arial", 9),
            bg="#35294F",
            fg=self.blanco,
            justify="left"
        ).pack()

        tk.Label(
            panel_reglas,
            text=(
                "📦 Común: +10 | 🎁 Raro: +25 | "
                "💎 Legendario: +50 | ☠️ Maldito: -20"
            ),
            font=("Arial", 9, "bold"),
            bg="#35294F",
            fg=self.dorado
        ).pack(pady=5)

        # ----------------------------------------------------
        # PANEL DE PUNTUACIÓN
        # ----------------------------------------------------

        panel_puntos = tk.Frame(
            self.ventana,
            bg=self.panel,
            padx=15,
            pady=10
        )
        panel_puntos.pack(fill="x", padx=35, pady=7)

        self.etiqueta_puntos = tk.Label(
            panel_puntos,
            text="⭐ Puntos: 0",
            font=("Arial", 15, "bold"),
            bg=self.panel,
            fg=self.dorado
        )
        self.etiqueta_puntos.pack()

        self.etiqueta_rango = tk.Label(
            panel_puntos,
            text="Rango: Aprendiz",
            font=("Arial", 11),
            bg=self.panel,
            fg=self.blanco
        )
        self.etiqueta_rango.pack(pady=3)

        # ----------------------------------------------------
        # PRESENTACIÓN DE LOS CUATRO COFRES
        # ----------------------------------------------------

        tk.Label(
            self.ventana,
            text="ELIGE TU DESTINO",
            font=("Arial", 13, "bold"),
            bg=self.fondo,
            fg=self.dorado
        ).pack(pady=8)

        panel_cofres = tk.Frame(
            self.ventana,
            bg=self.fondo
        )
        panel_cofres.pack(pady=5)

        # Cada cofre tiene un nombre, un premio y una condición.
        cofres = [
            ("📦", "COMÚN", "+10", "8 a 11 caracteres"),
            ("🎁", "RARO", "+25", "12 a 15 caracteres"),
            ("💎", "LEGENDARIO", "+50", "16 o más caracteres"),
            ("☠️", "MALDITO", "-20", "Contraseña inválida")
        ]

        # Recorremos los cofres para mostrarlos en pantalla.
        for emoji, nombre, puntos, condicion in cofres:

            tarjeta = tk.Frame(
                panel_cofres,
                bg=self.panel,
                padx=8,
                pady=9
            )
            tarjeta.pack(side="left", padx=5)

            tk.Label(
                tarjeta,
                text=emoji,
                font=("Arial", 22),
                bg=self.panel,
                fg=self.dorado
            ).pack()

            tk.Label(
                tarjeta,
                text=nombre,
                font=("Arial", 9, "bold"),
                bg=self.panel,
                fg=self.dorado
            ).pack()

            tk.Label(
                tarjeta,
                text=puntos + " puntos",
                font=("Arial", 10, "bold"),
                bg=self.panel,
                fg=self.verde if nombre != "MALDITO" else self.rojo
            ).pack()

            tk.Label(
                tarjeta,
                text=condicion,
                font=("Arial", 8),
                bg=self.panel,
                fg=self.blanco
            ).pack(pady=3)

        # ----------------------------------------------------
        # FORMULARIO PARA CREAR LA CONTRASEÑA
        # ----------------------------------------------------

        panel_formulario = tk.Frame(
            self.ventana,
            bg=self.panel,
            padx=20,
            pady=12
        )
        panel_formulario.pack(fill="x", padx=50, pady=12)

        tk.Label(
            panel_formulario,
            text="🔐 CREA TU CONTRASEÑA",
            font=("Arial", 14, "bold"),
            bg=self.panel,
            fg=self.dorado
        ).pack(pady=5)

        tk.Label(
            panel_formulario,
            text="¿Cuántos caracteres tendrá tu contraseña?",
            font=("Arial", 10),
            bg=self.panel,
            fg=self.blanco
        ).pack()

        # Campo para escribir la cantidad de caracteres.
        self.entrada_longitud = tk.Entry(
            panel_formulario,
            font=("Arial", 13),
            justify="center",
            width=15
        )
        self.entrada_longitud.pack(pady=6)

        tk.Label(
            panel_formulario,
            text="Escribe tu propia contraseña:",
            font=("Arial", 10),
            bg=self.panel,
            fg=self.blanco
        ).pack(pady=(5, 0))

        # Campo donde el jugador escribe su contraseña.
        self.entrada_contrasena = tk.Entry(
            panel_formulario,
            font=("Arial", 13),
            justify="center",
            width=30,
            show="*"
        )
        self.entrada_contrasena.pack(pady=6)

        # Variable que controla si la contraseña está visible.
        self.mostrar = False

        # Botón para mostrar u ocultar la contraseña.
        tk.Button(
            panel_formulario,
            text="Mostrar / Ocultar contraseña",
            command=self.alternar_contrasena,
            font=("Arial", 9),
            bg="#493B68",
            fg=self.blanco,
            activebackground="#625080",
            activeforeground=self.blanco,
            relief="flat",
            cursor="hand2"
        ).pack(pady=4)

        # ----------------------------------------------------
        # BOTÓN PARA COMPROBAR LA CONTRASEÑA
        # ----------------------------------------------------

        tk.Button(
            self.ventana,
            text="⚔️ COMPROBAR Y ABRIR COFRE ⚔️",
            command=self.jugar,
            font=("Arial", 13, "bold"),
            bg=self.dorado,
            fg="#21182D",
            activebackground="#FFE08A",
            relief="flat",
            padx=15,
            pady=10,
            cursor="hand2"
        ).pack(pady=8)

        # ----------------------------------------------------
        # ESPACIO PARA MOSTRAR EL RESULTADO
        # ----------------------------------------------------

        self.resultado = tk.Label(
            self.ventana,
            text="¡Escribe tu contraseña para comenzar la aventura!",
            font=("Arial", 11, "bold"),
            bg=self.fondo,
            fg=self.blanco,
            wraplength=800,
            justify="center"
        )
        self.resultado.pack(pady=7)

        # ----------------------------------------------------
        # BOTONES SECUNDARIOS
        # ----------------------------------------------------

        panel_botones = tk.Frame(
            self.ventana,
            bg=self.fondo
        )
        panel_botones.pack(pady=8)

        # Botón para consultar el historial.
        tk.Button(
            panel_botones,
            text="📜 Historial",
            command=self.mostrar_historial,
            font=("Arial", 10, "bold"),
            bg="#493B68",
            fg=self.blanco,
            activebackground="#625080",
            activeforeground=self.blanco,
            relief="flat",
            padx=12,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=7)

        # Botón para consultar las estadísticas.
        tk.Button(
            panel_botones,
            text="📊 Estadísticas",
            command=self.mostrar_estadisticas,
            font=("Arial", 10, "bold"),
            bg="#493B68",
            fg=self.blanco,
            activebackground="#625080",
            activeforeground=self.blanco,
            relief="flat",
            padx=12,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=7)

        # Botón para cerrar el juego.
        tk.Button(
            panel_botones,
            text="🚪 Salir",
            command=self.salir,
            font=("Arial", 10, "bold"),
            bg="#8E3545",
            fg=self.blanco,
            activebackground="#B84A5A",
            activeforeground=self.blanco,
            relief="flat",
            padx=12,
            pady=8,
            cursor="hand2"
        ).pack(side="left", padx=7)

        # Mensaje final de la ventana.
        tk.Label(
            self.ventana,
            text="Recuerda: una contraseña segura abre las puertas del tesoro.",
            font=("Arial", 9, "italic"),
            bg=self.fondo,
            fg="#BEB5D0"
        ).pack(side="bottom", pady=10)

    # ========================================================
    # MÉTODO PARA MOSTRAR U OCULTAR LA CONTRASEÑA
    # ========================================================

    def alternar_contrasena(self):

        # Cambiamos el estado de visibilidad.
        self.mostrar = not self.mostrar

        # Si está visible, mostramos los caracteres.
        if self.mostrar:
            self.entrada_contrasena.config(show="")

        # Si no está visible, ocultamos los caracteres.
        else:
            self.entrada_contrasena.config(show="*")

    # ========================================================
    # MÉTODO PRINCIPAL PARA JUGAR
    # ========================================================

    def jugar(self):

        # Obtenemos los datos escritos por el jugador.
        texto_longitud = self.entrada_longitud.get().strip()
        texto_contrasena = self.entrada_contrasena.get()

        # Comprobamos que los campos no estén vacíos.
        if not texto_longitud or not texto_contrasena:
            messagebox.showwarning(
                "Datos incompletos",
                "Debes escribir la longitud y tu contraseña."
            )
            return

        # Intentamos convertir la longitud a un número.
        try:
            longitud = int(texto_longitud)

        except ValueError:
            messagebox.showerror(
                "Dato incorrecto",
                "Debes escribir un número para indicar la longitud."
            )
            return

        # Si la longitud es menor de 8, no se juega la ronda.
        # El jugador puede corregirla sin perder puntos.
        if longitud < 8:
            messagebox.showwarning(
                "Longitud incorrecta",
                "La longitud mínima es de 8 caracteres.\n"
                "No has perdido puntos."
            )
            return

        # Comprobamos que la contraseña tenga exactamente
        # la cantidad de caracteres que indicó el jugador.
        if len(texto_contrasena) != longitud:
            messagebox.showwarning(
                "Longitud diferente",
                f"Indicaste {longitud} caracteres, pero escribiste "
                f"{len(texto_contrasena)}.\nNo pierdes puntos."
            )
            return

        # Si la longitud coincide, comprobamos la seguridad.
        resultado = self.juego.jugar_ronda(
            longitud,
            texto_contrasena
        )

        # Actualizamos los puntos y el rango en pantalla.
        self.actualizar_puntuacion()

        # Si la contraseña es válida, mostramos el cofre ganado.
        if resultado["valida"]:

            cofre = resultado["cofre"]

            mensaje = (
                f"🎉 ¡CONTRASEÑA VÁLIDA! 🎉\n\n"
                f"Encontraste el cofre {cofre.emoji} "
                f"{cofre.nombre.upper()}.\n"
                f"Ganaste {resultado['puntos']} puntos.\n\n"
                f"¡Excelente trabajo!"
            )

            self.resultado.config(
                text=mensaje,
                fg=self.verde
            )

            messagebox.showinfo(
                "¡Cofre encontrado!",
                mensaje
            )

        # Si la contraseña es inválida, aparece el cofre maldito.
        else:

            mensaje = (
                f"☠️ ¡COFRE MALDITO! ☠️\n\n"
                f"Has perdido 20 puntos.\n\n"
                f"Motivos:\n{resultado['mensaje']}"
            )

            self.resultado.config(
                text=mensaje,
                fg=self.rojo
            )

            messagebox.showerror(
                "Contraseña inválida",
                mensaje
            )

        # Limpiamos los campos para permitir otro intento.
        self.entrada_longitud.delete(0, tk.END)
        self.entrada_contrasena.delete(0, tk.END)

    # ========================================================
    # MÉTODO PARA ACTUALIZAR LOS PUNTOS Y EL RANGO
    # ========================================================

    def actualizar_puntuacion(self):

        # Mostramos los puntos acumulados.
        self.etiqueta_puntos.config(
            text=f"⭐ Puntos: {self.juego.puntaje}"
        )

        # Mostramos el rango actual del jugador.
        self.etiqueta_rango.config(
            text=f"Rango: {self.juego.obtener_rango()}"
        )

    # ========================================================
    # MÉTODO PARA MOSTRAR EL HISTORIAL
    # ========================================================

    def mostrar_historial(self):

        # Creamos una ventana adicional para el historial.
        ventana_historial = tk.Toplevel(self.ventana)

        ventana_historial.title("Historial de partidas")
        ventana_historial.geometry("500x400")
        ventana_historial.configure(bg=self.fondo)

        tk.Label(
            ventana_historial,
            text="📜 HISTORIAL DE AVENTURAS",
            font=("Arial", 15, "bold"),
            bg=self.fondo,
            fg=self.dorado
        ).pack(pady=15)

        # Creamos un cuadro de texto para mostrar los registros.
        cuadro = tk.Text(
            ventana_historial,
            font=("Arial", 10),
            bg=self.panel,
            fg=self.blanco,
            width=55,
            height=16
        )
        cuadro.pack(padx=15, pady=10)

        # Obtenemos las partidas guardadas.
        registros = self.juego.historial.mostrar()

        # Si no hay partidas, mostramos un mensaje.
        if not registros:
            cuadro.insert(
                tk.END,
                "Todavía no has jugado ninguna ronda."
            )

        else:
            # Recorremos el historial y mostramos cada partida.
            for numero, registro in enumerate(registros, start=1):

                cuadro.insert(
                    tk.END,
                    f"Partida {numero}\n"
                    f"Contraseña: {registro['contraseña']}\n"
                    f"Cofre: {registro['cofre']}\n"
                    f"Resultado: {registro['resultado']}\n"
                    f"Puntos: {registro['puntos']}\n"
                    f"------------------------------\n"
                )

        # Evitamos que el jugador modifique el historial.
        cuadro.config(state="disabled")

    # ========================================================
    # MÉTODO PARA MOSTRAR LAS ESTADÍSTICAS
    # ========================================================

    def mostrar_estadisticas(self):

        # Obtenemos las partidas válidas e inválidas.
        validas, invalidas = self.juego.historial.estadisticas()

        # Calculamos el total de partidas.
        total = validas + invalidas

        # Creamos el mensaje de estadísticas.
        mensaje = (
            f"📊 ESTADÍSTICAS DEL JUGADOR\n\n"
            f"Partidas realizadas: {total}\n"
            f"Contraseñas válidas: {validas}\n"
            f"Contraseñas inválidas: {invalidas}\n"
            f"Puntos acumulados: {self.juego.puntaje}\n"
            f"Racha actual: {self.juego.racha}\n"
            f"Rango: {self.juego.obtener_rango()}"
        )

        # Mostramos las estadísticas en una ventana emergente.
        messagebox.showinfo(
            "Estadísticas",
            mensaje
        )

    # ========================================================
    # MÉTODO PARA SALIR DEL JUEGO
    # ========================================================

    def salir(self):

        # Preguntamos al jugador antes de cerrar la ventana.
        respuesta = messagebox.askyesno(
            "Salir del juego",
            "¿Estás seguro de que quieres salir?"
        )

        # Si responde que sí, cerramos la ventana.
        if respuesta:
            self.ventana.destroy()

    # ========================================================
    # MÉTODO PARA INICIAR LA VENTANA
    # ========================================================

    def iniciar(self):

        # Mantenemos la ventana abierta hasta que el jugador salga.
        self.ventana.mainloop()


# ============================================================
# 7. EJECUCIÓN PRINCIPAL DEL PROGRAMA
# ============================================================

if __name__ == "__main__":

    # Creamos el objeto principal del juego.
    juego = JuegoCazador()

    # Creamos la interfaz gráfica y le entregamos el juego.
    interfaz = InterfazJuego(juego)

    # Iniciamos la ventana gráfica.
    interfaz.iniciar()

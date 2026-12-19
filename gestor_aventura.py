import random

from colores import color, texto
from animaciones import (limpiar_pantalla, pausar_continuar, mostrar_titulo, animar_cofre,
                         animar_entrenamiento, animar_mision, animar_combate, animar_compra,
                         animar_nivel, mostrar_derrota,)

from personaje import (dibujar_personaje, animar_equipar, mostrar_eleccion_genero,)

class gestorAventura:


    

    def __init__(self):
        print(texto("¡Bienvenido aventurero! 🎮", color.Verde, negrita=True))

    def elegir_genero(self):
        limpiar_pantalla()
        mostrar_titulo("👦 ELIGE A TU HÉROE")
        mostrar_eleccion_genero()
        opcion = input(texto("\nEscribe 1 o 2:", color.magenta))
        if opcion == "2":
            self.genero = "mujer"
        else:
            self.genero = "hombre"

    def jugar(self):
        """Bucle principal del juego: se repite hasta que el jugador
        salga, sea derrotado, o cierre la aplicación"""
        limpiar_pantalla()
        mostrar_titulo("🎮 SIMULADOR RPG - AVENTURA POR CONSOLA")
        nombre_ingresado = input(texto("ingresa el nombre de tu héroe:", color.green)).strip()
        if nombre_ingresado != "":
            self.nombre = nombre_ingresado
        self.elegir_genero()
        pausar_continuar("presiona ENTER para comenzar tu aventura...")

        jugando = True
        while jugando:
            if self.hp <= 0:
                mostrar_derrota()
                jugando = False
                break

            limpiar_pantalla()
            dibujar_personaje(self.genero, self.equipo)
            self.mostrar_fecha_aventurero()
            opcion = self.mostrar_menu()

            if opcion == "1":
                self.accion_abrir_cofre()
            elif opcion == "2":
                self.accion_entrenar()
            elif opcion == "3":
                self.accion_buscar_mision()
            elif opcion == "4":
                self.accion_combate()
            elif opcion == "5":
                self.accion_comprar()
            elif opcion == "6":
                self.accion_ver_ficha()
            elif opcion == "7":
                self.accion_tomar_pocion()
            elif opcion == "0":
                limpiar_pantalla()
                print(texto(f"¡Gracias por jugar, {self.nombre}! 👋", color.Verde, negrita=True))
                jugando = False
            else:
                print(texto("eres pelada para descansar?", color.red))
                pausar_continuar("")

    #10 Función Formatadora / Integradora
    def mostrar_ficha_aventurero(self):
        estado_salud = self.evaluar_salud(self.hp)
        print(texto("=" * 40, color.CIAN))
        print(texto(f"    📜 FICHA DEL AVENTURERO: {self.nombre.upper()}", color.CIAN, negrita=True))
        print(texto("=" * 40, color.CIAN))
        print(f" • Nivel              : {self.nivel}")
        print(f" • Estado de Salud    : {estado_salud} ({self.hp} HP)")
        print(f" • Oro en Mochila     : {self.oro} monedas")
        print(f" • Fuerza Alcanzada   : {self.fuerza} pts")
        print(f" • Experiencia        : {self.exp}/{self.exp_requerida} XP")
        print(f" • Pociones de vida   : {self.pociones}")
        print(texto("=" * 40, color.CIAN))
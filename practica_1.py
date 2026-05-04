#----------------------------------------------------
# Script de Python para probar ascii
#Autor: Carla Calle <ccallef1@est.ups.edu.ec>
#Fecha: 04/05/2026
#----------------------------------------------------

def main ():
    nombre = input("Holaaaa, ingresa tu nombre: ")
    print("-------------------------------------")
    apellido = input("Ingresa tu apellido: ")
    edad = input ("Ingresa tu edad: ")
    edad = int(edad)

    print("BIENVENIDO/A ", nombre, apellido, ". Tu edad es: ", edad)

    print(r"""
                       _____

                   .d88888888bo.

                 .d8888888888888b.

                 8888888888888888b

                 888888888888888888

                 888888888888888888

                  Y8888888888888888

            ,od888888888888888888P

         .'`Y8P'```'Y8888888888P'

       .'_   `  _     'Y88888888b

      /  _`    _ `      Y88888888b   ____

   _  | /  \  /  \      8888888888.d888888b.

  d8b | | /|  | /|      8888888888d8888888888b

 8888_\ \_|/  \_|/      d888888888888888888888b

 .Y8P  `'-.            d88888888888888888888888

/          `          `      `Y8888888888888888

|                        __    888888888888888P

 \                       / `   dPY8888888888P'

  '._                  .'     .'  `Y888888P`

     `"'-.,__    ___.-'    .-'

      `-._````  __..--'`

             ``````
""")
if __name__ == "__main__":
    main()
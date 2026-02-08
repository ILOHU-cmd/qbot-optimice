import tkinter as tk
from tkinter import messagebox

class TablaDibujo:
    def __init__(self, root):
        self.root = root
        self.root.title("Tabla de Dibujo")
        
        # Variables
        self.tamano = 0
        self.celdas = []
        self.pos_x = 0  # Columna (0-indexed internamente)
        self.pos_y = 0  # Fila (0-indexed internamente)
        self.color_actual = "black"
        self.canvas = None
        self.frame_tabla = None
        
        # Diccionario de colores
        self.colores = {
            'cd': 'black',
            'cr': 'red',
            'cb': 'blue',
            'cg': 'green'
        }
        
        # Configurar interfaz inicial
        self.setup_inicial()
    
    def setup_inicial(self):
        """Configurar pantalla inicial para pedir tamaño de tabla"""
        frame_input = tk.Frame(self.root, padx=20, pady=20)
        frame_input.pack()
        
        tk.Label(frame_input, text="Ingrese el tamaño de la tabla (ej: 3, 4, 5):").pack()
        
        self.entry_tamano = tk.Entry(frame_input)
        self.entry_tamano.pack(pady=10)
        self.entry_tamano.bind('<Return>', lambda e: self.crear_tabla())
        
        tk.Button(frame_input, text="Crear Tabla", command=self.crear_tabla).pack()
    
    def crear_tabla(self):
        """Crear la tabla según el tamaño especificado"""
        try:
            tamano_str = self.entry_tamano.get().strip()
            # Extraer solo números
            tamano_str = ''.join(filter(str.isdigit, tamano_str))
            self.tamano = int(tamano_str)
            
            if self.tamano < 1:
                raise ValueError
            
            # Limpiar ventana
            for widget in self.root.winfo_children():
                widget.destroy()
            
            # Crear interfaz principal
            self.setup_interfaz()
            
        except ValueError:
            messagebox.showerror("Error", "Por favor ingrese un número válido mayor a 0")
    
    def setup_interfaz(self):
        """Configurar interfaz principal con tabla y controles"""
        # Frame para la tabla
        self.frame_tabla = tk.Frame(self.root, padx=10, pady=10)
        self.frame_tabla.pack()
        
        # Crear celdas
        self.celdas = []
        tamano_celda = 40
        
        for i in range(self.tamano):
            fila = []
            for j in range(self.tamano):
                celda = tk.Canvas(
                    self.frame_tabla,
                    width=tamano_celda,
                    height=tamano_celda,
                    bg="white",
                    highlightthickness=1,
                    highlightbackground="gray"
                )
                celda.grid(row=i, column=j, padx=1, pady=1)
                fila.append(celda)
            self.celdas.append(fila)
        
        # Iniciar en posición 1,1 (que es 0,0 en el array)
        self.pos_x = 0
        self.pos_y = 0
        self.actualizar_posicion()
        
        # Frame para instrucciones
        frame_info = tk.Frame(self.root, padx=10, pady=10)
        frame_info.pack()
        
        info_text = """Controles:
r = derecha | l = izquierda | d = abajo | u = arriba
x = pintar celda | c + color = cambiar color
cd = negro | cr = rojo | cb = azul | cg = verde
n = nueva tabla | q = salir"""
        
        tk.Label(frame_info, text=info_text, justify=tk.LEFT, font=("Courier", 9)).pack()
        
        # Frame para entrada de comandos
        frame_comando = tk.Frame(self.root, padx=10, pady=10)
        frame_comando.pack()
        
        tk.Label(frame_comando, text="Comando:").pack(side=tk.LEFT)
        
        self.entry_comando = tk.Entry(frame_comando, width=10)
        self.entry_comando.pack(side=tk.LEFT, padx=5)
        self.entry_comando.bind('<Return>', lambda e: self.procesar_comando())
        self.entry_comando.focus()
        
        tk.Button(frame_comando, text="Ejecutar", command=self.procesar_comando).pack(side=tk.LEFT)
        
        # Label para mostrar posición y color actuales
        self.label_estado = tk.Label(
            self.root,
            text=f"Posición: ({self.pos_y + 1}, {self.pos_x + 1}) | Color: {self.color_actual}",
            font=("Arial", 10, "bold")
        )
        self.label_estado.pack(pady=5)
    
    def actualizar_posicion(self):
        """Actualizar visualización de la posición actual"""
        # Limpiar marcadores de todas las celdas
        for i in range(self.tamano):
            for j in range(self.tamano):
                self.celdas[i][j].config(highlightbackground="gray", highlightthickness=1)
        
        # Marcar celda actual
        self.celdas[self.pos_y][self.pos_x].config(highlightbackground="yellow", highlightthickness=3)
        
        # Actualizar label de estado
        if hasattr(self, 'label_estado'):
            self.label_estado.config(
                text=f"Posición: ({self.pos_y + 1}, {self.pos_x + 1}) | Color: {self.color_actual}"
            )
    
    def procesar_comando(self):
        """Procesar el comando ingresado por el usuario"""
        comando = self.entry_comando.get().lower().strip()
        self.entry_comando.delete(0, tk.END)
        
        if not comando:
            return
        
        # Procesar comandos de color (cd, cr, cb, cg)
        if comando in self.colores:
            self.color_actual = self.colores[comando]
            self.label_estado.config(
                text=f"Posición: ({self.pos_y + 1}, {self.pos_x + 1}) | Color: {self.color_actual}"
            )
            return
        
        # Procesar cada carácter del comando
        for char in comando:
            if char == 'r':  # Derecha
                if self.pos_x < self.tamano - 1:
                    self.pos_x += 1
            
            elif char == 'l':  # Izquierda
                if self.pos_x > 0:
                    self.pos_x -= 1
            
            elif char == 'd':  # Abajo
                if self.pos_y < self.tamano - 1:
                    self.pos_y += 1
            
            elif char == 'u':  # Arriba
                if self.pos_y > 0:
                    self.pos_y -= 1
            
            elif char == 'x':  # Pintar
                self.celdas[self.pos_y][self.pos_x].config(bg=self.color_actual)
            
            elif char == 'n':  # Nueva tabla
                self.reiniciar()
                return
            
            elif char == 'q':  # Salir
                self.root.quit()
                return
        
        self.actualizar_posicion()
    
    def reiniciar(self):
        """Reiniciar para crear una nueva tabla"""
        for widget in self.root.winfo_children():
            widget.destroy()
        self.__init__(self.root)

# Crear aplicación
if __name__ == "__main__":
    root = tk.Tk()
    app = TablaDibujo(root)
    root.mainloop()
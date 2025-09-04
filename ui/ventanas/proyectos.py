  # --------------------------- SECCION: PROYECTOS ---------------------------
        frame_proyectos = tk.Frame(contenedor_notebook, bg="white")
        self.secciones["Proyectos"] = frame_proyectos

        ttk.Label(frame_proyectos, text="Cargar Proyecto", font=("Arial", 16, "bold"), foreground="#2C3E50").pack(anchor="w", padx=20, pady=(20, 10))

        proyectos_frame = tk.Frame(frame_proyectos, bg="white", padx=30, pady=20, relief="groove", bd=2)
        proyectos_frame.pack(pady=10, padx=20, fill="x")

        proyectos_frame.grid_columnconfigure(1, weight=1)

        ttk.Label(proyectos_frame, text="Título del proyecto:").grid(row=0, column=0, sticky="e", pady=5, padx=5)
        entry_Titulo_Proyecto = ttk.Entry(proyectos_frame)
        entry_Titulo_Proyecto.grid(row=0, column=1, sticky="ew", pady=5)

        ttk.Label(proyectos_frame, text="Responsable:").grid(row=1, column=0, sticky="e", pady=5, padx=5)
        combo_responsable = ttk.Combobox(proyectos_frame, values=["Carolina Mtp", "Sara Neiret", "Guido Gandolfo"], state="readonly")
        combo_responsable.grid(row=1, column=1, sticky="ew", pady=5)

        ttk.Label(proyectos_frame, text="Fecha de inicio:").grid(row=2, column=0, sticky="e", pady=5, padx=5)
        entry_fecha_inicio = ttk.Entry(proyectos_frame)
        entry_fecha_inicio.insert(0, "YYYY-MM-DD")
        entry_fecha_inicio.grid(row=2, column=1, sticky="ew", pady=5)

        ttk.Label(proyectos_frame, text="Objetivo:").grid(row=3, column=0, sticky="ne", pady=5, padx=5)
        texto_objetivo = tk.Text(proyectos_frame, height=5, width=40, font=("Arial", 9))
        texto_objetivo.grid(row=3, column=1, sticky="ew", pady=5)

        ttk.Button(proyectos_frame, text="Guardar Proyecto",
                   #command=tu_funcion_guardar_proyecto, # <-- Descomentar y asignar función cuando se implemente
                   style="Primary.TButton").grid(row=4, column=0, columnspan=2, pady=20)


import heapq

# Grafo de la republica mexicana (los pesos son los km entre las capitales de cada estado)
republica_mexicana = {
    'baja_california_sur' : [('baja_california',1002)],
    'baja_california' : [('baja_california_sur',1002),('sonora',533)],
    'sonora' : [('sinaloa',612),('chihuahua',455),('baja_california',533)],
    'chihuahua' : [('durango',574),('coahuila',658),('sonora',455),('sinaloa',739)],
    'coahuila' : [('zacatecas',334),('nuevo_leon',71),('chihuahua',658),('durango',510)],
    'nuevo_leon' : [('san_luis_potosi',397),('tamaulipas',241),('coahuila',71),('zacatecas',392)],
    'tamaulipas' : [('veracruz',703),('nuevo_leon',241),('san_luis_potosi',257)],
    'sinaloa' : [('nayarit',417),('durango',248),('chihuahua',739),('sonora',612)],
    'durango' : [('nayarit',460),('zacatecas',289),('coahuila',510),('chihuahua',574),('sinaloa',248)],
    'zacatecas' : [('aguascalientes',104),('guanajuato',309),('san_luis_potosi',183),('nuevo_leon',392),('coahuila',334),('durango',289),('nayarit',275),('jalisco',351)],
    'san_luis_potosi' : [('queretaro',160),('hidalgo',418),('veracruz',505),('tamaulipas',257),('nuevo_leon',397),('zacatecas',183),('guanajuato',123)],
    'veracruz' : [('puebla',173),('oaxaca',272),('chiapas',647),('tabasco',566),('tamaulipas',703),('san_luis_potosi',505),('hidalgo',278)],
    'nayarit' : [('jalisco',183),('zacatecas',275),('durango',460),('sinaloa',417)],
    'aguascalientes' : [('zacatecas',104),('jalisco',171)],
    'jalisco' : [('colima',176),('michoacan',292),('guanajuato',278),('aguascalientes',171),('zacatecas',351),('nayarit',183)],
    'guanajuato' : [('queretaro',148),('san_luis_potosi',123),('zacatecas',309),('jalisco',278),('michoacan',176)],
    'queretaro' : [('hidalgo',179),('san_luis_potosi',160),('guanajuato',148),('michoacan',190),('estado_de_mexico',165)],
    'colima' : [('michoacan',264),('jalisco',176)],
    'michoacan' : [('guerrero',298),('estado_de_mexico',234),('queretaro',190),('guanajuato',176),('jalisco',292),('colima',264)],
    'estado_de_mexico' : [('guerrero',193),('morelos',135),('ciudad_de_mexico',53),('puebla',154),('tlaxcala',180),('hidalgo',152),('queretaro',165),('michoacan',234)],
    'hidalgo' : [('puebla',129),('tlaxcala',101),('veracruz',278),('san_luis_potosi',418),('queretaro',179),('estado_de_mexico',152)],
    'ciudad_de_mexico' : [('morelos',44),('estado_de_mexico',53)],
    'tlaxcala' : [('puebla',50),('hidalgo',101),('estado_de_mexico',180)],
    'guerrero' : [('oaxaca',298),('puebla',280),('morelos',155),('estado_de_mexico',193),('michoacan',298)],
    'morelos' : [('puebla',157),('ciudad_de_mexico',44),('estado_de_mexico',135),('guerrero',155)],
    'puebla' : [('oaxaca',339),('veracruz',173),('tlaxcala',50),('hidalgo',129),('estado_de_mexico',154),('morelos',157),('guerrero',280)],
    'oaxaca' : [('chiapas',385),('veracruz',272),('puebla',339),('guerrero',298)],
    'chiapas' : [('tabasco',139),('veracruz',647),('oaxaca',385)],
    'tabasco' : [('chiapas',139),('campeche',335),('veracruz',566)],
    'campeche' : [('quintana_roo',235),('yucatan',166),('tabasco',335)],
    'quintana_roo' : [('yucatan',305),('campeche',235)],
    'yucatan' : [('campeche',166),('quintana_roo',305)]   
}

def ruta_mas_corta(mapa, origen, destino):

    # Inicializamos las distancias a los demás estados como infinitas y la del estado de origen en 0 por ser el incio
    distancia_estados = {estado : float('inf') for estado in mapa}
    distancia_estados[origen] = 0
    # Insertamos en la cola de prioridad el estado incial (origen)
    cola_novisitados = [(0,origen)]
    # Diccionario para guardar los padres del nodo/estado
    padres_anteriores = {nodo : None for nodo in mapa}
    padres_anteriores[origen] = ' '

    # Contenedor de estados que ya han sido visitados para no volver a calcular su distancia
    visitados = set()

    # Mientras haya estados sin visitar calculamos las distancias para llegar
    while cola_novisitados:
        # Obtenemos el estado con menor distancia almacenado
        distancia_actual, estado_actual = heapq.heappop(cola_novisitados)

        # Si el estado sacado de la cola es el estado destino salimos del ciclo de calcular la distancia a los estados
        if(estado_actual == destino):
            break

        # Para cada estado vecino obtenemos la distancia acumulada que tiene
        for estado_vecino, distancia_capital in mapa[estado_actual]:
            if(estado_vecino not in visitados):
                nueva_distancia = distancia_actual + distancia_capital
                # Si la distancia para llegar a ese estado vecino es menor a la almacenada anteriormente la actualizamos
                if(nueva_distancia < distancia_estados[estado_vecino]):
                    distancia_estados[estado_vecino] = nueva_distancia
                    padres_anteriores[estado_vecino] = estado_actual
                    heapq.heappush(cola_novisitados, (nueva_distancia,estado_vecino))
        
        # Marcamos como visitado el estado actual del cual generamos sus estados vecinos
        visitados.add(estado_actual)

    # Construimos la ruta obtenida y el costo del recorrido
    ruta = [destino]
    costo = 0
    # Mientras el ultimo estado de la ruta no sea el estado de origen obtenemos y agregamos el estado padre de ese estado
    while ruta[-1] != origen:
        estado_siguiente = padres_anteriores[ruta[-1]]

        # Obtenemos la distancia entre el ultimo estado de la lista y su estado padre
        for estado, distancia in mapa[ruta[-1]]:
            # Al llegar al estado padre sumamos el costo de su distancia y salimos del for
            if estado == estado_siguiente:
                costo+= distancia
                break
        ruta.append(padres_anteriores[ruta[-1]])
    ruta.reverse()

    print(f"Ruta más corta {ruta}")
    print(f"Costo del recorrido : {costo} km")


ruta_mas_corta(republica_mexicana, 'baja_california_sur', 'yucatan')
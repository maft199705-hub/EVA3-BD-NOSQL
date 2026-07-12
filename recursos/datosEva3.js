use UsuariosNetflix

db.createCollection("Usuarios")

db.Usuarios.insertMany([
    
    { _id: 1, nombre: "Diego Muñoz", 
    email: "diego.m@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Premium"], pantallas_activas: 2, costo: 10990, meses_inactivo: 0 } },

    { _id: 2, nombre: "Diego Muñoz", 
    email: "diego.ingles@netflix.cl", 
    configuracion: { idioma: "Inglés", dispositivo_principal: "Notebook" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 1, costo: 5490, meses_inactivo: 0 } },

    { _id: 3, nombre: "Diego Muñoz", 
    email: "diego.inactivo@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 0, costo: 8320, meses_inactivo: 4 } },

    { _id: 4, nombre: "Valentina Rojas", 
    email: "vale.r@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 1, costo: 8320, meses_inactivo: 0 } },

    { _id: 5, nombre: "Matías Silva", 
    email: "matias.s@netflix.cl", 
    configuracion: { idioma: "Inglés", dispositivo_principal: "Notebook" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 0, costo: 5490, meses_inactivo: 14 } },

    { _id: 6, nombre: "Francisca Soto", email: "fran.s@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Premium", "Miembro Extra"], pantallas_activas: 4, costo: 13480, meses_inactivo: 0 } },

    { _id: 7, nombre: "Sebastián Contreras", 
    email: "seba.c@netflix.cl", configuracion: { idioma: "Español", dispositivo_principal: "Tablet" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 2, costo: 8320, meses_inactivo: 0 } },

    { _id: 8, nombre: "Camila Fuentes", 
    email: "cami.f@netflix.cl", configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Premium"], pantallas_activas: 3, costo: 10990, meses_inactivo: 0 } },

    { _id: 9, nombre: "Alejandro Reyes", 
    email: "ale.r@netflix.cl", configuracion: { idioma: "Inglés", dispositivo_principal: "Console" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 0, costo: 5490, meses_inactivo: 13 } },

    { _id: 10, nombre: "Javiera Morales", 
    email: "javi.m@netflix.cl", configuracion: { idioma: "Español", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 2, costo: 8320, meses_inactivo: 0 } },

    { _id: 11, nombre: "Nicolás Vergara", 
    email: "nico.v@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Premium"], pantallas_activas: 1, costo: 10990, meses_inactivo: 0 } },

    { _id: 12, nombre: "Catalina Araya", 
    email: "cata.a@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Notebook" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 0, costo: 5490, meses_inactivo: 2 } },

    { _id: 13, nombre: "Gonzalo Castro", 
    email: "gonza.c@netflix.cl", 
    configuracion: { idioma: "Portugués", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 0, costo: 8320, meses_inactivo: 12 } },

    { _id: 14, nombre: "Constanza Espinoza", 
    email: "conny.e@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Tablet" }, 
    suscripcion: { planes: ["Premium", "Miembro Extra"], pantallas_activas: 3, costo: 13480, meses_inactivo: 0 } },

    { _id: 15, nombre: "Joaquín Valenzuela", 
    email: "joaco.v@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 1, costo: 5490, meses_inactivo: 0 } },

    { _id: 16, nombre: "Fernanda Tapia", 
    email: "fer.t@netflix.cl", 
    configuracion: { idioma: "Inglés", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 0, costo: 8320, meses_inactivo: 8 } },

    { _id: 17, nombre: "Cristóbal Carrasco", 
    email: "cris.c@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Console" }, 
    suscripcion: { planes: ["Premium"], pantallas_activas: 4, costo: 10990, meses_inactivo: 0 } },

    { _id: 18, nombre: "Ignacio Sepúlveda", 
    email: "nacho.s@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 0, costo: 5490, meses_inactivo: 15 } },

    { _id: 19, nombre: "María Sanhueza", 
    email: "cote.s@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Estándar", "Miembro Extra"], pantallas_activas: 2, costo: 10810, meses_inactivo: 0 } },

    { _id: 20, nombre: "Felipe Henríquez", 
    email: "felipe.h@netflix.cl", 
    configuracion: { idioma: "Inglés", dispositivo_principal: "Notebook" }, 
    suscripcion: { planes: ["Premium"], pantallas_activas: 0, costo: 10990, meses_inactivo: 7 } },

    { _id: 21, nombre: "Bárbara Muñoz", 
    email: "barbi.m@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 1, costo: 5490, meses_inactivo: 0 } },

    { _id: 22, nombre: "Andrés Gutiérrez", 
    email: "andres.g@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Tablet" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 2, costo: 8320, meses_inactivo: 0 } },

    { _id: 23, nombre: "Carolina Alvarez", 
    email: "caro.a@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Premium"], pantallas_activas: 3, costo: 10990, meses_inactivo: 0 } },

    { _id: 24, nombre: "Rodrigo Bravo", 
    email: "rodrigo.b@netflix.cl", 
    configuracion: { idioma: "Inglés", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 0, costo: 5490, meses_inactivo: 16 } },

    { _id: 25, nombre: "Daniela Pinto", 
    email: "dani.p@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Notebook" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 2, costo: 8320, meses_inactivo: 0 } },

    { _id: 26, nombre: "Manuel Saavedra", 
    email: "manuel.s@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Premium", "Miembro Extra"], pantallas_activas: 4, costo: 13480, meses_inactivo: 0 } },

    { _id: 27, nombre: "Paulina Godoy", 
    email: "pau.g@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 1, costo: 5490, meses_inactivo: 0 } },

    { _id: 28, nombre: "Gabriel Cáceres", 
    email: "gabo.c@netflix.cl", 
    configuracion: { idioma: "Inglés", dispositivo_principal: "Console" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 2, costo: 8320, meses_inactivo: 0 } },

    { _id: 29, nombre: "Natalia Ortiz", 
    email: "naty.o@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smartphone" }, 
    suscripcion: { planes: ["Estándar"], pantallas_activas: 0, costo: 8320, meses_inactivo: 3 } },

    { _id: 30, nombre: "Aníbal Pinto", 
    email: "anibal.p@netflix.cl", 
    configuracion: { idioma: "Español", dispositivo_principal: "Smart TV" }, 
    suscripcion: { planes: ["Básico"], pantallas_activas: 0, costo: 5490, meses_inactivo: 12 } }

]);

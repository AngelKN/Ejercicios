const express = require("express");
const app = express();

app.use(express.json());

// "Base de datos" en memoria
let equipos = [
  { id: 1, nombre: "Prensa Hidráulica", estado: "activo" },
  { id: 2, nombre: "Torno CNC", estado: "inactivo" }
];

// CREATE
app.post("/equipos", (req, res) => {
  const nuevoEquipo = {
    id: equipos.length + 1,
    nombre: req.body.nombre,
    estado: req.body.estado
  };

  equipos.push(nuevoEquipo);
  res.status(201).json(nuevoEquipo);
});

// READ
app.get("/equipos", (req, res) => {
  res.json(equipos);
});

// UPDATE
app.put("/equipos/:id", (req, res) => {
  const id = parseInt(req.params.id);
  const equipo = equipos.find(e => e.id === id);

  if (!equipo) {
    return res.status(404).json({ error: "Equipo no encontrado" });
  }

  equipo.nombre = req.body.nombre || equipo.nombre;
  equipo.estado = req.body.estado || equipo.estado;

  res.json(equipo);
});

// DELETE
app.delete("/equipos/:id", (req, res) => {
  const id = parseInt(req.params.id);
  equipos = equipos.filter(e => e.id !== id);

  res.json({ mensaje: "Equipo eliminado" });
});

app.listen(3000, () => {
  console.log("Servidor CRUD corriendo en puerto 3000");
});

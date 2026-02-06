const express = require("express");
const fs = require("fs");

const app = express();

app.get("/equipos", (req, res) => {
  fs.readFile("equipos_activos.json", "utf8", (err, data) => {
    if (err) {
      return res.status(500).json({ error: "No se pudo leer el archivo" });
    }

    const equipos = JSON.parse(data);
    res.json(equipos);
  });
});

app.listen(3000, () => {
  console.log("Servidor corriendo en puerto 3000");
});

app.get("/estado", (req, res) => {
  res.json({ sistema: "operativo" });
});


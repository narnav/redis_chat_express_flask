import express from "express";
import { createClient } from "redis";

const app = express();

// Publisher
const publisher = createClient();
publisher.connect();

// Subscriber
const subscriber = createClient();
subscriber.connect();

subscriber.subscribe("chat", (message) => {
  console.log("Express received:", message);
});

app.get("/send", async (req, res) => {
  await publisher.publish("chat", "Hello from Express!");
  res.send("Message sent from Express");
});

app.listen(3000, () => {
  console.log("Express running on port 3000");
});

const canvas = document.getElementById("game");
const ctx = canvas.getContext("2d");

const ws = new WebSocket("ws://localhost:8765");

let playerId = parseInt(prompt("Enter 1 or 2 to choose your paddle:"), 10);
let state = null;

ws.onmessage = (event) => {
  state = JSON.parse(event.data);
};

document.addEventListener("keydown", (e) => {
  let input = null;
  if (["ArrowUp", "w"].includes(e.key)) input = "up";
  else if (["ArrowDown", "s"].includes(e.key)) input = "down";
  else if (["ArrowLeft", "a"].includes(e.key)) input = "left";
  else if (["ArrowRight", "d"].includes(e.key)) input = "right";

  if (input) {
    ws.send(JSON.stringify({ player: playerId, input }));
  }
});

function draw() {
  ctx.fillStyle = "black";
  ctx.fillRect(0, 0, canvas.width, canvas.height);

  if (!state) {
    requestAnimationFrame(draw);
    return;
  }

  // paddles
  ctx.fillStyle = "white";
  const [p1x, p1y, p1w, p1h] = state.player1;
  const [p2x, p2y, p2w, p2h] = state.player2;
  ctx.fillRect(p1x, p1y, p1w, p1h);
  ctx.fillRect(p2x, p2y, p2w, p2h);

  // ball
  const [bx, by, bw, bh] = state.ball;
  ctx.beginPath();
  ctx.arc(bx + bw / 2, by + bh / 2, bw / 2, 0, Math.PI * 2);
  ctx.fill();

  // center line
  ctx.fillRect(canvas.width / 2 - 1, 0, 2, canvas.height);

  requestAnimationFrame(draw);
}

draw();

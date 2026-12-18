// Reusable retrieval-practice quiz. Markup:
// <div class="quiz">
//   <div class="q" data-answer="2" data-why="Explanation shown after answering">
//     <p>Question?</p>
//     <label><input type="radio"> Option A</label> ... (answer index is 0-based)
//   </div>
// </div>
// Immediate feedback: the chosen option turns green/red and the reason appears.
(function () {
  function init(q, n) {
    var answer = parseInt(q.dataset.answer, 10);
    var labels = q.querySelectorAll("label");
    var why = document.createElement("div");
    why.className = "why";
    q.appendChild(why);
    labels.forEach(function (label, i) {
      var input = label.querySelector("input");
      input.name = "q" + n;
      input.addEventListener("change", function () {
        labels.forEach(function (l) { l.classList.remove("right", "wrong"); });
        label.classList.add(i === answer ? "right" : "wrong");
        why.textContent = (i === answer ? "Correct. " : "Not quite. ") + (q.dataset.why || "");
      });
    });
  }
  document.addEventListener("DOMContentLoaded", function () {
    document.querySelectorAll(".quiz .q").forEach(init);
  });
})();

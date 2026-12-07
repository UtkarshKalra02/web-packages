// Missed-call calculator on ai-receptionist.html. Uses only the visitor's own numbers.
(function () {
  var f = document.getElementById('calc'); if (!f) return;
  var $ = function (id) { return document.getElementById(id); };
  var inr = function (n) { return '₹' + Math.round(n).toLocaleString('en-IN'); };
  function calc() {
    var missed = +$('c-missed').value, ratio = +$('c-ratio').value, value = +$('c-value').value, days = +$('c-days').value;
    var bookings = missed * days / ratio;
    $('o-missed').textContent = missed; $('o-ratio').textContent = '1 in ' + ratio;
    $('o-value').textContent = inr(value); $('o-days').textContent = days;
    $('r-money').textContent = inr(bookings * value);
    $('r-bookings').textContent = Math.round(bookings).toLocaleString('en-IN');
  }
  f.addEventListener('input', calc); calc();
})();

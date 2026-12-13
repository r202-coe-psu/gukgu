(function () {
  var RULES = {
    length: function (v) { return v.length >= 8; },
    upper: function (v) { return /[A-Z]/.test(v); },
    digit: function (v) { return /[0-9]/.test(v); },
    special: function (v) { return /[^A-Za-z0-9]/.test(v); }
  };
  var GREEN = '#16a34a';
  var RED = '#dc2626';

  function addToggle(input) {
    var wrapper = document.createElement('div');
    wrapper.style.position = 'relative';
    wrapper.style.width = '100%';
    input.parentNode.insertBefore(wrapper, input);
    wrapper.appendChild(input);
    input.style.paddingRight = '2.5rem';

    var button = document.createElement('button');
    button.type = 'button';
    button.style.cssText =
      'position:absolute;top:0;bottom:0;right:0;width:2.5rem;' +
      'display:flex;align-items:center;justify-content:center;' +
      'background:none;border:none;cursor:pointer;';
    button.innerHTML = '<i class="ph ph-eye"></i>';
    wrapper.appendChild(button);

    button.addEventListener('click', function () {
      var show = input.type === 'password';
      input.type = show ? 'text' : 'password';
      button.innerHTML = show
        ? '<i class="ph ph-eye-slash"></i>'
        : '<i class="ph ph-eye"></i>';
    });
  }

  function addChecker(input, hintBox) {
    var items = hintBox.querySelectorAll('[data-rule]');
    function check() {
      var value = input.value;
      var allOk = true;
      items.forEach(function (item) {
        var ok = RULES[item.dataset.rule](value);
        item.style.color = ok ? GREEN : RED;
        if (!ok) { allOk = false; }
      });
      input.style.setProperty('border-color', allOk ? GREEN : RED, 'important');
    }
    input.addEventListener('input', check);
    check();
  }

  document.addEventListener('DOMContentLoaded', function () {
    document.querySelectorAll('input[type="password"]').forEach(function (input) {
      addToggle(input);
    });
    document.querySelectorAll('[data-password-hint]').forEach(function (hintBox) {
      var input = document.getElementById(hintBox.dataset.passwordHint);
      if (input) { addChecker(input, hintBox); }
    });
  });
})();
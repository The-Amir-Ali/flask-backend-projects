const usernameInp = document.querySelector('#username-inp');
const passwordInp = document.querySelector('#password-inp');
const eyeBtn = document.querySelector('.eye-btn');
const form = document.querySelector('.signup-form');
const cont = document.querySelector('.cont');
const usernameRegex = /^[a-zA-Z0-9_]+$/;
let isUesrnameAvailable = null;

usernameInp.addEventListener('beforeinput', (e) => {
  if (
    e.data !== null &&
    (!usernameRegex.test(e.data) ||
      (/^[0-9_]/.test(e.data) && e.currentTarget.selectionStart === 0))
  ) {
    e.preventDefault();
  }
  const errText = document.querySelector('.error');
  if (errText !== null) {
    errText.remove();
  }
});

usernameInp.addEventListener('input', async (e) => {
  let request = await fetch(checkUsernameURL, {
    method: 'POST',
    headers: { 'Content-Type': 'application/json' },
    body: JSON.stringify({ username: e.currentTarget.value }),
  });
  let response = await request.json();
  isUesrnameAvailable = await response.isAvailable;

  if (!isUesrnameAvailable) {
    const errText = document.createElement('p');
    errText.classList.add('error');
    errText.textContent = 'Username Already in Use!';
    usernameInp.insertAdjacentElement('afterend', errText);
  }
});

passwordInp.addEventListener('input', () => {
  const passErrText = document.querySelector('.pass-error');
  if (passErrText !== null) {
    passErrText.remove();
  }
});

eyeBtn.addEventListener('click', (e) => {
  eyeBtn.classList.toggle('on');
  if (eyeBtn.classList.contains('on')) {
    eyeBtn.style.removeProperty('text-decoration');
    passwordInp.type = 'password';
  } else {
    eyeBtn.style.textDecoration = '1px solid line-through black';
    passwordInp.type = 'text';
  }
});

form.addEventListener('submit', (e) => {
  if (!isUesrnameAvailable) {
    e.preventDefault();
    const passPElement = document.querySelector('.pass-error');
    if (passPElement) {
      passPElement.remove();
    }
    return;
  }

  const ps = document.querySelectorAll('p');
  if (ps.length >= 1) {
    ps.forEach((el) => {
      el.remove();
    });
  }
  if (usernameInp.value.length === 0) {
    const errText = document.createElement('p');
    errText.classList.add('error');
    errText.textContent = 'Username should be atleast 1 character';
    usernameInp.insertAdjacentElement('afterend', errText);
    e.preventDefault();
  } else if (passwordInp.value.length < 6) {
    const passErrText = document.createElement('p');
    passErrText.classList.add('pass-error');
    passErrText.textContent = 'Password should be atleast 6 characters';
    cont.insertAdjacentElement('beforeend', passErrText);
    e.preventDefault();
  }
});

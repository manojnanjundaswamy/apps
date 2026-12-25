/* A small Shikaku to play on the guide. Farms come from Bedtime Barn; each has exactly one answer. */
(function () {
  var F = [[4, 4, [[0, 1, 4], [0, 2, 4], [2, 3, 4], [3, 3, 4]]], [5, 5, [[1, 0, 4], [1, 2, 4], [0, 4, 4], [2, 0, 3], [4, 1, 3], [2, 3, 3], [4, 4, 3], [4, 2, 1]]], [6, 6, [[1, 0, 5], [1, 2, 6], [3, 3, 4], [0, 5, 4], [2, 4, 6], [3, 1, 4], [4, 3, 2], [5, 1, 3], [5, 4, 2]]]]
  var C = ['#F6B8A6', '#FFD98A', '#B9E3C6', '#B8D4F5', '#D9C6F2', '#F7C6DA', '#CFE59B', '#F3CFA2', '#A9DDD8']
  var box = document.getElementById('shikaku'); if (!box) return
  var g = box.querySelector('.sk'), say = box.querySelector('.sk-say'), W, H, N, R, from = null, to = null, n = 0, key = [0, 0]
  var first = say.textContent
  function rect(a, b) { return [Math.min(a[0], b[0]), Math.min(a[1], b[1]), Math.max(a[0], b[0]), Math.max(a[1], b[1])] }
  function has(q, r, c) { return r >= q[0] && r <= q[2] && c >= q[1] && c <= q[3] }
  function area(q) { return (q[2] - q[0] + 1) * (q[3] - q[1] + 1) }
  function start(k) { n = k; W = F[k][0]; H = F[k][1]; N = F[k][2]; R = []; from = to = null; key = [0, 0]; say.textContent = first; draw() }
  function el(q, cls, col) { var d = document.createElement('i'); d.className = cls; d.style.cssText = 'left:' + q[1] / W * 100 + '%;top:' + q[0] / H * 100 + '%;width:' + (q[3] - q[1] + 1) / W * 100 + '%;height:' + (q[2] - q[0] + 1) / H * 100 + '%' + (col ? ';--c:' + col : ''); return d }
  function draw() {
    g.innerHTML = ''; g.style.setProperty('--w', W); g.style.setProperty('--h', H)
    R.forEach(function (q) { g.appendChild(el(q, 'r', C[q[4]])) })
    if (from) { var q = rect(from, to); var d = el(q, 'd'); d.dataset.size = area(q); g.appendChild(d) }
    if (document.activeElement === g) g.appendChild(el([key[0], key[1], key[0], key[1]], 'k'))
    N.forEach(function (x) { var b = document.createElement('b'); b.textContent = x[2]; b.style.cssText = 'left:' + (x[1] + .5) / W * 100 + '%;top:' + (x[0] + .5) / H * 100 + '%'; g.appendChild(b) })
  }
  function put(q) {
    var on = R.filter(function (x) { return x[0] === q[0] && x[1] === q[1] && x[2] === q[2] && x[3] === q[3] })
    var nums = N.filter(function (x) { return has(q, x[0], x[1]) })
    if (area(q) === 1 && !(nums.length && nums[0][2] === 1) || on.length) { R = R.filter(function (x) { return !has(x, q[0], q[1]) }); say.textContent = first; return draw() }
    if (nums.length !== 1) say.textContent = nums.length ? 'That holds ' + nums.length + ' numbers. Every rectangle holds exactly one.' : 'There is no number in that one.'
    else if (nums[0][2] !== area(q)) say.textContent = 'That covers ' + area(q) + ' squares, but the number is ' + nums[0][2] + '.'
    else {
      R = R.filter(function (x) { return x[2] < q[0] || x[0] > q[2] || x[3] < q[1] || x[1] > q[3] }); q[4] = N.indexOf(nums[0]) % C.length; R.push(q)
      var left = W * H - R.reduce(function (s, x) { return s + area(x) }, 0)
      say.textContent = left ? left + (left === 1 ? ' square' : ' squares') + ' to go.' : n < 2 ? 'Solved. The next size is above.' : 'Solved, all three. Bedtime Barn has a new one every day.'
    }
    draw()
  }
  function at(e) { var b = g.getBoundingClientRect(); return [Math.max(0, Math.min(H - 1, Math.floor((e.clientY - b.top) / b.height * H))), Math.max(0, Math.min(W - 1, Math.floor((e.clientX - b.left) / b.width * W)))] }
  g.tabIndex = 0; g.setAttribute('role', 'application'); g.setAttribute('aria-label', 'Puzzle grid. Arrow keys move, Enter marks the first and then the opposite corner of a rectangle.')
  g.addEventListener('pointerdown', function (e) { g.setPointerCapture(e.pointerId); from = to = at(e); draw(); e.preventDefault() })
  g.addEventListener('pointermove', function (e) { if (!from) return; to = at(e); draw() })
  g.addEventListener('pointerup', function (e) { if (!from) return; to = at(e); var q = rect(from, to); from = to = null; put(q) })
  g.addEventListener('pointercancel', function () { from = to = null; draw() })
  g.addEventListener('keydown', function (e) {
    var m = { ArrowUp: [-1, 0], ArrowDown: [1, 0], ArrowLeft: [0, -1], ArrowRight: [0, 1] }[e.key]
    if (m) { key = [Math.max(0, Math.min(H - 1, key[0] + m[0])), Math.max(0, Math.min(W - 1, key[1] + m[1]))]; if (from) to = key }
    else if (e.key === 'Enter' || e.key === ' ') { if (from) { var q = rect(from, key); from = to = null; put(q) } else from = to = key }
    else if (e.key === 'Escape') from = to = null; else return
    e.preventDefault(); draw()
  })
  g.addEventListener('focus', draw); g.addEventListener('blur', draw)
  box.querySelectorAll('.sk-bar button').forEach(function (b) { b.addEventListener('click', function () { box.querySelectorAll('.sk-bar button').forEach(function (x) { x.setAttribute('aria-pressed', x === b) }); start(+b.dataset.n) }) })
  start(0)
})()

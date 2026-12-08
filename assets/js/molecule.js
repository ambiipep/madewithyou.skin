/* Live hero graphic: golden glass peptide molecule (three.js r160).
   Falls back to the static hero image if WebGL is missing, fails, or the visitor prefers reduced motion. */
import * as THREE from './three.module.min.js';
import { RoomEnvironment } from './RoomEnvironment.js';

const hero = document.querySelector('.hero');
const cv = document.getElementById('mol');
const reduce = matchMedia('(prefers-reduced-motion: reduce)').matches;

if (hero && cv && !reduce) {
  try { start(); } catch (e) { console.warn('molecule off:', e); }
}

function start() {
  const r = new THREE.WebGLRenderer({ canvas: cv, antialias: true, powerPreference: 'low-power' });
  r.setPixelRatio(Math.min(devicePixelRatio || 1, 2));
  r.outputColorSpace = THREE.SRGBColorSpace;
  r.toneMapping = THREE.ACESFilmicToneMapping;
  r.toneMappingExposure = 1.25;

  const scene = new THREE.Scene();
  const pm = new THREE.PMREMGenerator(r);
  scene.environment = pm.fromScene(new RoomEnvironment(), 0.04).texture;

  // warm dark-brown backdrop (matches the page colour at the edges)
  const bg = document.createElement('canvas'); bg.width = bg.height = 512;
  const g = bg.getContext('2d'), gr = g.createRadialGradient(256, 230, 10, 256, 256, 330);
  gr.addColorStop(0, '#5a3820'); gr.addColorStop(0.45, '#33221a'); gr.addColorStop(1, '#1a120e');
  g.fillStyle = gr; g.fillRect(0, 0, 512, 512);
  const bgt = new THREE.CanvasTexture(bg); bgt.colorSpace = THREE.SRGBColorSpace; scene.background = bgt;

  const cam = new THREE.PerspectiveCamera(35, 1.5, 0.1, 100); cam.position.set(0, 0.2, 11.5);

  const key = new THREE.DirectionalLight(0xffd2a0, 2.2); key.position.set(-4, 5, 6); scene.add(key);
  const rim = new THREE.DirectionalLight(0xffa860, 2.6); rim.position.set(5, -2, -6); scene.add(rim);

  const glass = new THREE.MeshPhysicalMaterial({
    color: 0xfff0dc, metalness: 0, roughness: 0.03, transmission: 1, thickness: 0.8, ior: 1.45,
    attenuationColor: new THREE.Color(0xd08a3a), attenuationDistance: 3.2,
    clearcoat: 1, clearcoatRoughness: 0.05, specularIntensity: 1, envMapIntensity: 1.6
  });
  const core = new THREE.MeshBasicMaterial({ color: 0xffa94d }); // opaque, so it shows through the glass

  // halo sprite texture
  const hc = document.createElement('canvas'); hc.width = hc.height = 128;
  const hg = hc.getContext('2d'), hgr = hg.createRadialGradient(64, 64, 0, 64, 64, 64);
  hgr.addColorStop(0, 'rgba(255,190,110,0.9)'); hgr.addColorStop(0.35, 'rgba(255,150,70,0.25)'); hgr.addColorStop(1, 'rgba(255,140,60,0)');
  hg.fillStyle = hgr; hg.fillRect(0, 0, 128, 128);
  const halo = new THREE.CanvasTexture(hc);
  const haloMat = new THREE.SpriteMaterial({ map: halo, blending: THREE.AdditiveBlending, depthWrite: false, transparent: true, opacity: 0.38 });

  // molecule: zigzag backbone, two branches up, one down (same shape as the logo)
  const N = [
    [-3.3, -0.35, 0.0, 0.34], [-2.0, 0.45, 0.2, 0.58], [-0.65, -0.3, -0.1, 0.62], [0.7, 0.45, 0.15, 0.6],
    [2.0, -0.3, -0.1, 0.52], [3.2, 0.4, 0.1, 0.34], [-2.0, 1.85, 0.0, 0.38], [0.7, 1.85, 0.1, 0.38], [-0.65, -1.7, 0.0, 0.38]
  ];
  const B = [[0, 1], [1, 2], [2, 3], [3, 4], [4, 5], [1, 6], [3, 7], [2, 8]];
  const mol = new THREE.Group(); scene.add(mol);
  const seg = innerWidth < 700 ? 40 : 56;
  const sph = new THREE.SphereGeometry(1, seg, seg / 2 | 0);
  const nodes = N.map(([x, y, z, s], i) => {
    const m = new THREE.Mesh(sph, glass); m.position.set(x, y, z); m.scale.setScalar(s); mol.add(m);
    const c = new THREE.Mesh(sph, core); c.scale.setScalar(s * 0.45); c.position.copy(m.position); mol.add(c);
    const h = new THREE.Sprite(haloMat); h.scale.setScalar(s * 3.2); h.position.copy(m.position); mol.add(h);
    return { m, c, h, base: new THREE.Vector3(x, y, z), ph: i * 1.7 };
  });
  const cyl = new THREE.CylinderGeometry(0.11, 0.11, 1, 20, 1, true);
  const bonds = B.map(() => { const b = new THREE.Mesh(cyl, glass); mol.add(b); return b; });
  const up = new THREE.Vector3(0, 1, 0), tmp = new THREE.Vector3();
  function placeBonds() {
    B.forEach(([a, b], i) => {
      const pa = nodes[a].m.position, pb = nodes[b].m.position, bd = bonds[i];
      tmp.subVectors(pb, pa); const len = tmp.length();
      bd.position.copy(pa).addScaledVector(tmp, 0.5); bd.scale.set(1, len, 1);
      bd.quaternion.setFromUnitVectors(up, tmp.normalize());
    });
  }

  // orbit ring
  const ringMat = new THREE.MeshPhysicalMaterial({ color: 0xffd7a0, roughness: 0.1, metalness: 0.2, emissive: 0x8a4a18, emissiveIntensity: 0.5, clearcoat: 1, envMapIntensity: 2 });
  const ring = new THREE.Mesh(new THREE.TorusGeometry(4.3, 0.035, 12, 220), ringMat);
  ring.rotation.set(1.22, 0.28, 0.0); scene.add(ring);

  // drifting golden dust
  const P = innerWidth < 700 ? 90 : 160, pos = new Float32Array(P * 3), spd = new Float32Array(P);
  for (let i = 0; i < P; i++) { pos[i * 3] = (Math.random() - 0.5) * 16; pos[i * 3 + 1] = (Math.random() - 0.5) * 9; pos[i * 3 + 2] = (Math.random() - 0.5) * 6 - 1; spd[i] = 0.08 + Math.random() * 0.25; }
  const pg = new THREE.BufferGeometry(); pg.setAttribute('position', new THREE.BufferAttribute(pos, 3));
  const dust = new THREE.Points(pg, new THREE.PointsMaterial({ map: halo, size: 0.22, transparent: true, opacity: 0.7, depthWrite: false, blending: THREE.AdditiveBlending, sizeAttenuation: true }));
  scene.add(dust);

  // input: drag / pointer tilt, scroll
  let tx = 0, ty = 0, rx = 0, ry = 0, drag = null, spin = 0, spinV = 0;
  hero.addEventListener('pointermove', e => {
    const b = hero.getBoundingClientRect();
    if (drag) { spinV += (e.clientX - drag) * 0.006; drag = e.clientX; }
    tx = ((e.clientX - b.left) / b.width - 0.5) * 0.6; ty = ((e.clientY - b.top) / b.height - 0.5) * 0.4;
  });
  hero.addEventListener('pointerdown', e => { drag = e.clientX; });
  addEventListener('pointerup', () => { drag = null; });
  hero.addEventListener('pointerleave', () => { tx = ty = 0; drag = null; });

  function size() {
    const w = hero.clientWidth, h = hero.clientHeight || w / 1.5;
    r.setSize(w, h, false); cam.aspect = w / h;
    cam.position.z = w / h < 1.2 ? 15 : 12.5; cam.updateProjectionMatrix();
  }
  new ResizeObserver(size).observe(hero); size();

  let vis = true, last = performance.now(), t = 0, shown = false;
  new IntersectionObserver(es => { vis = es[0].isIntersecting; if (vis) loop(); }).observe(hero);
  document.addEventListener('visibilitychange', () => { if (!document.hidden) { last = performance.now(); loop(); } });

  let raf = 0;
  function loop() { if (!raf) raf = requestAnimationFrame(frame); }
  function frame(now) {
    raf = 0; if (!vis || document.hidden) return;
    const dt = Math.min(0.05, (now - last) / 1000); last = now; t += dt;
    const s = Math.min(1, scrollY / (innerHeight || 800));
    spinV *= 0.94; spin += spinV;
    rx += (ty - rx) * 0.05; ry += (tx - ry) * 0.05;
    const open = 1 + s * 0.35;                       // molecule opens up as you scroll
    nodes.forEach(n => {
      n.m.position.set(n.base.x * open, n.base.y * open + Math.sin(t * 1.3 + n.ph) * 0.06, n.base.z + Math.cos(t + n.ph) * 0.08);
      n.c.position.copy(n.m.position); n.h.position.copy(n.m.position);
      n.c.scale.setScalar(n.m.scale.x * (0.45 + Math.sin(t * 2 + n.ph) * 0.04));
    });
    placeBonds();
    mol.rotation.set(-0.15 + rx + s * 0.5, Math.sin(t * 0.25) * 0.5 + ry + spin + s * 2.2, Math.sin(t * 0.2) * 0.05);
    mol.position.y = 0.55 + Math.sin(t * 0.6) * 0.08 - s * 0.6; ring.position.y = 0.55 - s * 0.6;
    ring.rotation.z = t * 0.15 + s * 1.5; ring.rotation.x = 1.22 + Math.sin(t * 0.3) * 0.05 + rx;
    for (let i = 0; i < P; i++) { let y = pos[i * 3 + 1] + spd[i] * dt; if (y > 4.8) y = -4.8; pos[i * 3 + 1] = y; pos[i * 3] += Math.sin(t * 0.5 + i) * 0.002; }
    pg.attributes.position.needsUpdate = true;
    r.render(scene, cam);
    if (!shown) { shown = true; hero.classList.add('gl'); }
    loop();
  }
  loop();
}

// Small 3D objects, one per kind of work. First pass: placeholder so the stage can be judged alone.
export function buildProps(THREE) {
  const group = new THREE.Group();
  return { group, update() {} };
}

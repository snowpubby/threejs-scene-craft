// Create a pivot at the artwork's normalized anchor (left/top = 0, right/bottom = 1).
export function mountLayer(THREE, parent, plane, { width, height, anchor, position }) {
  const pivot = new THREE.Group();
  pivot.position.fromArray(position);
  parent.add(pivot);
  plane.position.set((0.5 - anchor[0]) * width, (anchor[1] - 0.5) * height, 0);
  pivot.add(plane);
  return pivot;
}

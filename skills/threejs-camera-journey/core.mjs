// Pass Three.js Curve instances in world coordinates. Both paths use normalized arc length.
export function applyShot(camera, shot, seconds) {
  const progress = Math.max(0, Math.min(1, (seconds - shot.start) / shot.duration));
  const distance = shot.ease ? shot.ease(progress) : progress;
  camera.position.copy(shot.path.getPointAt(distance));
  camera.lookAt(shot.target.getPointAt(distance));
  camera.fov = shot.fovStart + (shot.fovEnd - shot.fovStart) * progress;
  camera.updateProjectionMatrix();
}

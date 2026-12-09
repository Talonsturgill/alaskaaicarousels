// The escape hatch's registry. scripts/video_kit.py install rewrites this file from the .tsx files
// in this folder (and any --custom folder), each a default export React.FC<CustomShotProps>.
import type React from 'react';
export const CUSTOM: Record<string, React.FC<any>> = {};

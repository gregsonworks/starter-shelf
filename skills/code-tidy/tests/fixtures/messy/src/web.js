import React, { useState, useEffect } from 'react';
import * as lodash from 'lodash';
import { format } from './fmt';

export function Title({ text }) {
  const [n, setN] = useState(0);
  return format(text) + n + setN;
}

function clampValue(value, lo, hi) {
  if (value < lo) {
    return lo;
  }
  if (value > hi) {
    return hi;
  }
  return value;
}

export const clampCopy = (value, lo, hi) => {
  if (value < lo) {
    return lo;
  }
  if (value > hi) {
    return hi;
  }
  return value;
};

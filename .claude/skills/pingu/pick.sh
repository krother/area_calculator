#!/usr/bin/env bash
names=(pPingu pSkipper pKowalski pRico pPrivate pFeathers pMumble pGloria pTux pWaddles pFlipper pPebbles pOswald pChilly pNoot pCookie pBiscuit pZiggy pTuxedo pIceberg)
echo "${names[RANDOM % ${#names[@]}]}"

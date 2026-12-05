# 41 — [0.2,1] certificato: Taylor model shiftato + propagazione vettoriale

> **Nota storica (2026-12-05).** Documento del periodo di sviluppo:
> descrive lo stato del lavoro alla data indicata. Lo stato corrente è
> in [`../STATUS.md`](../STATUS.md); il paper finale è
> [`paper-v1.0`](../paper/f4_positivity.pdf) (40 pagine) e gli audit
> v1/delta sono chiusi con la release computazionale `v0.1.1`. Le
> affermazioni del tipo «da fare», «non ancora», «in corso» o «`v0.1.1`
> non è taggato» descrivono lo stato storico e sono superate.

## Stato

- \([0.2,1]\) chiuso con un certificato vettoriale su 800 celle;
  massimo \(E_4=1.989201\cdot10^{-13}\) (cella \([0.2,0.201]\)).
- Certificato `results/certificates/f4_vector_02_1.json`
  (sha256 `73eb5d7d474b6be0b25fc939068aae3d59d019ff55ac2b65b668c87f9b27b0c0`),
  checker `scripts/check_f4_vector.py`; `--full` ricontrolla tutte
  le 800 celle.
- \([0.01,0.2]\) compatto riparato (commit `0039832`) e rigenerato con
  provenienza (`commit`, `code_sha256`, log dello stesso run); i numeri
  corretti a \(r=0.002\) sono nel §REVIEW_02.
- Resta la dominanza \([1,\infty)\), poi documentazione, tag `v0.1.1`
  e nuovo audit. `v0.1.0` resta congelato.

> **Nota (REVIEW_03).** Il commit `40c5dcd` corregge la coda \(H_j\),
> salva `e4_upper`/`M_upper` e porta lo shift a uno schema con
> provenienza. I certificati sono stati rigenerati a quel commit; gli
> hash in questa pagina sono quelli nuovi. I checker `--full` passano
> su tutte le 190 e 800 celle.

## REVIEW_02: provenienza e checker

I rilievi di REVIEW_02 sono stati applicati anche al certificato
vettoriale: il JSON registra `commit`, `dirty_code`, `code_sha256`
(hash dei sorgenti esatti) e `shift_sha256`; il log è scritto dallo
stesso run e contiene gli stessi hash. I checker verificano geometria
(larghezza, centro), parametri, provenienza (hash corrente e al commit
dichiarato) e ricalcolano un campione di celle; la positività è
controllata in Arb, non con `float`. Per il compatto i numeri della
documentazione sono stati corretti a \(r=0.002\): \(M=1.1473\),
resto \(1.79\cdot10^{-97}\), lower \(5.0427829\cdot10^{-46}\).

Certificati correnti (dopo REVIEW_03, commit `40c5dcd`):

| certificato | sha256 canonico | sha256 del file |
|---|---|---|
| `f4_compact_001_02.json` | `bc8280f6…e8200aa` | `5b9b6f66…e13cef64` |
| `f4_vector_02_1.json` | `73eb5d7d…b27b0c0` | `802275f9…8c515da` |
| `f_shift_all_030.json` | `10419755…2702e40b` | `1bca1e1c…3c6c7ca1` |

I valori `sha256` dei JSON sono hash canonici del payload (escluso il
campo `sha256` stesso), non `sha256sum` del file; la tabella riporta
entrambi.

Dettagli punto per punto in `docs/review/REVIEW_02_RESPONSE.md`.

## Perché la propagazione scalare non era riparabile

Il punto \(c+iR_{\rm big}\) non è il sup. La norma certificata
\(E_0=1.532\cdot10^{-6}\) è solo \(3.4\times\) sopra la norma stretta
delle derivate di \(\delta_0\) (\(4.47\cdot10^{-7}\) su \([0.2,0.201]\)):
la "coda relativa" \(2.6\cdot10^{-18}\) non era la quantità giusta.
Anche con il sup corretto, la propagazione scalare perde troppa
informazione: a \(t=0.2\) il \(\delta_4\) vero è \(\sim10^{-15}\)
relativo, contro il bound scalare \(3\cdot10^{-2}\).

Inoltre il disco grande \(R=0.19\) quasi tocca la diramazione \(t=0\):
il sup di \(1/M_k\) su quel disco non è il valore puntuale, e i bound
di Cauchy con il punto non sono validi.

## Ingredienti del nuovo certificato

1. **Numeratori shiftati.** A \(X_0=3/10\), \(Y_0=\pi e^{4X_0}\),
   i numeratori \(N_1,\dots,N_4\) di
   \(f_k(s_1)=e^{a_kx-b_ky}N_k/(d_kx^{m_k})\) hanno tutti i
   coefficienti in \(u=x-X_0\), \(z=y-Y_0\) positivi.
   Certificato `f_shift_all_030.json` (sha256
   `104197550be2165375a768e146640ac0f5d6d4f8e2018d6327431a3e2702e40b`),
   verificato in Arb. Per \(x\ge X_0\) e \(y\ge Y_0\),
   \(N_k(x,y)\ge N_k(X_0,Y_0)>0\); sulla curva \(y=\pi e^{4x}\),
   \(x\ge X_0\) implica \(y\ge Y_0\).

2. **Disco piccolo \(\rho=0.002\).** Su ogni arco del bordo:
   \(- \) \texttt{Re}\(N_k>0\) con aritmetica polare (modulo e argomento
     intervallari);
   \(- \) \(\operatorname{Re}N_k\) è armonica, quindi positiva anche
     all'interno (principio del minimo): niente zeri e
     \(|N_k|\ge\min_{\rm bordo}\operatorname{Re}N_k\);
   \(- \) Taylor model di \(N_k\) (coefficienti puntuali fino a \(J=80\),
     resto crudo su \(\rho_2=0.004\)) per il massimo di \(|N_k|\).

3. **Bound \(M_k\).** Poiché \((a_{k+1},b_{k+1})=2(a_k,b_k)\), i fattori
   esponenziali si cancellano:
   \[
   |1/M_k|=\frac{|P_k|^2}{|P_{k+1}|}
   \le \frac{\max|N_k|^2}{\min|N_{k+1}|}
   \frac{d_{k+1}x_{\max}^{m_{k+1}}}{d_k^2x_{\min}^{2m_k}}.
   \]
   Il codice chiama `M` il bound di \(1/M_k\); i valori del certificato
   sulla prima cella \([0.2,0.201]\) (centro \(0.2005\)) sono
   \[
   M_0\le5.61974\cdot10^{-3},\quad M_1\le3.60232\cdot10^{-3},\quad
   M_2\le3.02297\cdot10^{-3},\quad M_3\le4.27711\cdot10^{-3}.
   \]
   A \(c=0.2\) i bound rigorosi sono
   \(5.62383, 3.60702, 3.03042, 4.29775\cdot10^{-3}\).
   I vecchi valori \(3.19,2.03,1.63\cdot10^{-3}\) erano una variante
   più stretta (fattori \(x_{\max}^4\)) non usata dal codice.

4. **\(H_j\) uniformi.** \(H_j=(1/M_k)^{(j)}(c)/j!\) fino a \(J=80\),
   resi uniformi sulla cella con
   \[
   H_j^{\sup}=\sum_{m=j}^{J}\binom mj|H_m|h^{m-j}
   +\frac{M_k}{\rho^j}\binom{J+1}{j}
   \frac{q^{J+1-j}}{1-r_{\max}},
   \quad q=h/\rho,\quad
   r_{\max}=q\frac{J+2}{J+2-j}.
   \]
   La versione precedente con \((J+1)^j/j!\) e \(1/(1-q)\) è falsa
   per \(j=1\) (vedi REVIEW_03 §3.1); la coda reale è trascurabile,
   ma il bound va corretto e il certificato rigenerato.

5. **\(e_0\) vettoriale.** Dalla serie theta intervallare \(n=2,\dots,40\)
   di \(\delta_0=\rho/s_1\), più la coda \(n>40\) via \(T_r\) e Leibniz
   su \(1/s_1\). Su \([0.2,0.201]\): massimo
   \(e_0(8)\approx4.246\cdot10^{-7}\) (il massimo reale di
   \(|\delta_0^{(8)}|/8!\) è circa \(1.81\cdot10^{-9}\)).

6. **Propagazione vettoriale.** Con
   \(\delta_{k+1}=2\delta_k+\delta_k^2+
   [(\delta_k')^2-(1+\delta_k)\delta_k'']h_k\),
   \[
   e_{k+1}(r)\le 2e_k(r)+\sum_{i=0}^r e_k(i)e_k(r-i)
   +\sum_{i+j+k=r}(i+1)(j+1)e_k(i+1)e_k(j+1)H_k
   \]
   \[
   +\sum_{j+k=r}(j+2)(j+1)e_k(j+2)H_k
   +\sum_{i+j+k=r}e_k(i)(j+2)(j+1)e_k(j+2)H_k.
   \]
   Il vettore finale \(e_4(0)\) è il bound su \(|\delta_4|\).

## Risultati

- 800 celle \([0.2+0.001j,\,0.201+0.001j]\), \(j=0,\dots,799\).
- Massimo \(E_4=1.989201\cdot10^{-13}\) nella prima cella.
- Ultima cella \([0.999,1]\): \(E_4=1.362\cdot10^{-207}\).
- \(E_4<1\) implica \(f_4(s)=f_4(s_1)(1+\delta_4)>0\), perché
  \(f_4(s_1)>0\) per \(N_4>0\).

## Cosa resta

- Dominanza \([1,\infty)\): operatore completo \(D_t^r\), `yi` centrato,
  \(C_r\) e \(K\).
- Documentazione, nuovo tag `v0.1.1`, nuovo audit.

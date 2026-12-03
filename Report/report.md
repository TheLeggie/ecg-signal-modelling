% =========================================================================
% Modelowanie Matematyczne 2026/2027 - semestr zimowy
% Zadanie projektowe nr 1: Modelowanie sygnałów elektrokardiograficznych
% Zespół nr 3: Karol Wójcik, Julian Sowiński
%
% Cały raport w jednym pliku. Logo: wgraj plik logo_mini.png do projektu
% (bez niego dokument też się skompiluje, tylko bez logo).
% =========================================================================
\documentclass[11pt,a4paper]{article}

% --- język i czcionki -----------------------------------------------------
\usepackage[T1]{fontenc}
\usepackage[utf8]{inputenc}
\usepackage[polish]{babel}
\usepackage{lmodern}

% --- układ strony ---------------------------------------------------------
\usepackage[margin=2.5cm]{geometry}
\usepackage{indentfirst}
\usepackage{microtype}
\setlength{\emergencystretch}{2em}

% --- matematyka -----------------------------------------------------------
\usepackage{amsmath}
\usepackage{amssymb}
\usepackage{bm}

% --- rysunki, tabele, liczby ----------------------------------------------
\usepackage{graphicx}
\usepackage{booktabs}
\usepackage{longtable}
\usepackage{float}
\usepackage{siunitx}
\sisetup{output-decimal-marker={,}}

% --- listingi kodu (MATLAB) -----------------------------------------------
\usepackage{xcolor}
\usepackage{listings}
\lstset{
  language=Matlab,
  basicstyle=\ttfamily\footnotesize,
  keywordstyle=\color{blue!70!black},
  commentstyle=\color{green!45!black},
  stringstyle=\color{red!65!black},
  numbers=left,
  numberstyle=\tiny\color{gray},
  breaklines=true,
  frame=single,
  showstringspaces=false,
  tabsize=4,
  inputencoding=utf8,
  extendedchars=true,
  literate={ą}{{\k{a}}}1 {ć}{{\'c}}1 {ę}{{\k{e}}}1 {ł}{{\l{}}}1
           {ń}{{\'n}}1 {ó}{{\'o}}1 {ś}{{\'s}}1 {ź}{{\'z}}1 {ż}{{\.z}}1
           {Ą}{{\k{A}}}1 {Ć}{{\'C}}1 {Ę}{{\k{E}}}1 {Ł}{{\L{}}}1
           {Ń}{{\'N}}1 {Ó}{{\'O}}1 {Ś}{{\'S}}1 {Ź}{{\'Z}}1 {Ż}{{\.Z}}1
}
\renewcommand{\lstlistingname}{Listing}

% --- odnośniki: klikalny tylko spis treści ---------------------------------
\usepackage[colorlinks=true, linkcolor=blue]{hyperref}
% numery wzorów, tabel, punktów i cytowania jako zwykły tekst (bez linków)
\AtBeginDocument{%
  \let\refzlinkiem\ref
  \renewcommand{\ref}[1]{\refzlinkiem*{#1}}%
  \let\citezlinkiem\cite
  \renewcommand{\cite}[1]{\begin{NoHyper}\citezlinkiem{#1}\end{NoHyper}}%
}

% --- pomocnicze -----------------------------------------------------------
% znacznik miejsc do uzupełnienia (usunąć przed oddaniem)
\newcommand{\douzup}[1]{\textcolor{gray}{\textit{[#1]}}}
% nagłówek bibliografii jak we wzorze ("Źródła" zamiast "Literatura")
\addto\captionspolish{\renewcommand{\refname}{Źródła}}

% =========================================================================
\begin{document}

% --- strona tytułowa ------------------------------------------------------
\begin{titlepage}
  \centering
  \IfFileExists{logo_mini.png}{\includegraphics[width=0.55\textwidth]{logo_mini.png}\par}{}
  \vspace{2.5cm}
  {\Huge Modelowanie sygnałów\\[0.2em] elektrokardiograficznych\par}
  \vspace{1.5cm}
  {\Large Modelowanie Matematyczne 2026/2027\\ semestr zimowy\par}
  \vspace{2cm}
  {\large Zadanie Projektowe nr 1\par}
  \vspace{1.2cm}
  {\large Zespół nr 3\\
          Autorzy: Karol Wójcik, Julian Sowiński\\
          Prowadzący: Jakub Wagner\par}
  \vfill
  {\small Oświadczamy, że niniejsza praca, stanowiąca podstawę do uznania
          osiągnięcia efektów uczenia się z~przedmiotu Modelowanie
          Matematyczne, została wykonana przez nas samodzielnie.\par}
  \vspace{1cm}
  {\small Warszawa, \today\par}
\end{titlepage}

% --- spis treści ----------------------------------------------------------
\tableofcontents
\newpage

% =========================================================================
% Przyjęte oznaczenia i akronimy (uzupełniane na końcu, zgodnie z tekstem)
% =========================================================================
\section*{Przyjęte oznaczenia i akronimy}
\addcontentsline{toc}{section}{Przyjęte oznaczenia i akronimy}

\subsection*{Akronimy}
\begin{longtable}{@{}p{0.18\textwidth}p{0.76\textwidth}@{}}
EKG     & elektrokardiogram, sygnał elektrokardiograficzny \\
FFT     & szybka transformata Fouriera (ang.~\emph{Fast Fourier Transform}) \\
MIT-BIH & MIT-BIH Arrhythmia Database -- baza nagrań EKG \\
MLII    & zmodyfikowane odprowadzenie kończynowe II (ang.~\emph{modified limb lead II}) -- kanał nagrań MIT-BIH, w~którym elektrody umieszczone są na klatce piersiowej \\
RMSE    & pierwiastek błędu średniokwadratowego (ang.~\emph{Root Mean Square Error}) \\
SNR     & stosunek sygnału do szumu (ang.~\emph{Signal-to-Noise Ratio}) \\
R--R    & odstęp czasu między kolejnymi załamkami R \\
\end{longtable}

\subsection*{Oznaczenia}
\begin{longtable}{@{}p{0.18\textwidth}p{0.76\textwidth}@{}}
\multicolumn{2}{@{}l}{\textit{Model}} \\[1mm]
$t$                 & czas [s] \\
$x(t)$, $y(t)$      & zmienne pomocnicze modelu (punkt na okręgu jednostkowym) \\
$z(t)$              & sygnał EKG \\
$z_0$               & wartość początkowa sygnału, $z(0)$ \\
$f_h$               & tętno [Hz] \\
$f_r$               & częstotliwość oddechu [Hz] \\
$A$                 & amplituda wahań linii bazowej wywołanych oddechem \\
$\omega$            & pulsacja cyklu pracy serca, $\omega = 2\pi f_h$ [rad/s] \\
$\varphi(t)$        & faza cyklu pracy serca, $\varphi\in[-\pi,\pi]$ \\
$i$                 & numer załamka: 1 -- P, 2 -- Q, 3 -- R, 4 -- S, 5 -- T \\
$\vartheta_i$       & faza, w~której występuje $i$-ty załamek [rad] \\
$a_i$               & amplituda $i$-tego załamka \\
$b_i$               & szerokość $i$-tego załamka [rad] \\
$\xi_i(t)$          & odległość fazowa od $i$-tego załamka, $\xi_i = \varphi - \vartheta_i$ \\
$h_i$               & wysokość $i$-tego załamka, $h_i = a_i b_i^2/\omega$ \\
$\Phi_0(t)$         & przebieg bazowy oddechu \\
$\Phi_i(t)$         & przebieg bazowy $i$-tego załamka \\[2mm]
\multicolumn{2}{@{}l}{\textit{Estymacja}} \\[1mm]
$t_k$, $z_k$        & chwila pobrania i~wartość $k$-tej próbki sygnału \\
$N$                 & liczba próbek \\
$f_s$, $\Delta t$   & częstotliwość i~okres próbkowania \\
$\bm{z}$            & wektor próbek sygnału \\
$\bm{q}$            & wektor 12 parametrów nieliniowych \\
$\bm{c}$            & wektor 7 parametrów liniowych \\
$\mathbf{M}(\bm{q})$ & macierz przebiegów bazowych ($N\times 7$) \\
$J$                 & funkcja celu (suma kwadratów reszt) \\
$\bm{x}$            & zmienne pomocnicze optymalizacji (po skalowaniu) \\
$\bm{s}$            & wektor skal parametrów nieliniowych \\
$\bm{q}^{(0)}$      & punkt startowy \\
$\hat{\ }$          & estymata wielkości (np.\ $\hat{\bm{q}}$, $\hat z_k$) \\[2mm]
\multicolumn{2}{@{}l}{\textit{Punkt startowy i~więzy}} \\[1mm]
$t_{R,j}$           & chwila $j$-tego wykrytego załamka R \\
$T_{RR}$            & typowy odstęp R--R, $T_{RR} = 1/f_h$ \\
$\tau$              & czas liczony względem załamka R \\
$\bar z(\tau)$      & uśredniony cykl pracy serca \\
$\kappa_i$          & kierunek $i$-tego załamka ($+1$ w~górę, $-1$ w~dół) \\
$\tau_i$, $w_i$     & położenie i~szerokość połówkowa $i$-tego załamka w~uśrednionym cyklu [s] \\
$\Delta z$          & zakres sygnału, $\Delta z = \max z - \min z$ \\
$\tilde h_i$        & wysokość $i$-tego załamka odniesiona do zakresu sygnału \\
$b_{\min}$          & minimalna szerokość załamka (jedna próbka) \\
$V$                 & miara naruszenia więzów \\
$K$                 & współczynnik kary \\[2mm]
\multicolumn{2}{@{}l}{\textit{Eksperymenty}} \\[1mm]
$p$                 & poziom szumu (ułamek zakresu sygnału) \\
$\sigma$            & odchylenie standardowe szumu \\
$\varepsilon_k$     & zmienna losowa o~rozkładzie $\mathcal{N}(0,1)$ \\
$R^2$               & współczynnik determinacji \\
$e_{\max}$          & maksymalny błąd punktowy \\
$L$                 & liczba powtórzeń w~metodzie Monte Carlo \\
$\hat\beta^{(l)}$   & estymata parametru $\beta$ w~$l$-tym powtórzeniu \\
$\overline{\Delta\beta}$ & obciążenie estymaty parametru $\beta$ \\
$\sigma_{\hat\beta}$ & odchylenie standardowe estymaty parametru $\beta$ \\
$\delta_\beta$      & błąd względny estymaty parametru $\beta$ [\%] \\
\end{longtable}

\newpage

% =========================================================================
% 1. Wprowadzenie  (Osoba A)
% =========================================================================
\section{Wprowadzenie}

\subsection{Sformułowanie problemu}\label{sec:problem}
Przedmiotem pracy jest dynamiczny model sygnału elektrokardiograficznego (EKG)
zaproponowany w~\cite{mcsharry2003}. Model ma postać układu trzech równań
różniczkowych zwyczajnych:
\begin{equation}\label{eq:model}
\begin{cases}
\dfrac{dx(t)}{dt} = -2\pi f_h\, y(t)\\[3mm]
\dfrac{dy(t)}{dt} = 2\pi f_h\, x(t)\\[3mm]
\dfrac{dz(t)}{dt} = A\sin(2\pi f_r t)
  - \displaystyle\sum_{i=1}^{5} a_i\,\xi_i(t)\,e^{-\xi_i^2(t)/2b_i^2}
\end{cases}
\end{equation}
z~warunkami początkowymi $x(0)=-1$, $y(0)=0$, $z(0)=z_0$, gdzie
\begin{equation}\label{eq:xi}
\xi_i(t) = \operatorname{atan2}\bigl(y(t),\,x(t)\bigr) - \vartheta_i,
\qquad i = 1,\dots,5.
\end{equation}

Zmienne $x$ i~$y$ nie reprezentują wielkości fizycznych. Punkt $(x,y)$ obiega
okrąg jednostkowy, wykonując jeden obieg na każde uderzenie serca, a
$\operatorname{atan2}(y,x)\in[-\pi,\pi]$ wyznacza fazę cyklu pracy serca.
Sygnałem EKG jest $z(t)$.

Składniki sumy w~\eqref{eq:model} odpowiadają pięciu załamkom pojedynczego
uderzenia serca: P, Q, R, S i~T ($i = 1,\dots,5$). Każdy załamek opisują trzy
parametry: $\vartheta_i\in[-\pi,\pi]$ określa fazę, w~której występuje,
$b_i>0$ jego szerokość, a~$a_i\in\mathbb{R}$ amplitudę. Pozostałe parametry to
tętno $f_h>0$, częstotliwość oddechu $f_r>0$, amplituda wywołanych oddechem
wahań linii bazowej (ang.~\emph{baseline wander}) $A>0$ oraz wartość
początkowa $z_0$. Łącznie model ma 19 parametrów.

Celem pracy jest opracowanie programu, który na podstawie próbek sygnału $z(t)$
wyznacza estymaty wszystkich 19 parametrów, a~następnie zbadanie:
\begin{itemize}
  \item poprawności estymacji na danych syntetycznych, wygenerowanych przez
        rozwiązanie układu~\eqref{eq:model},
  \item wpływu niepewności wartości $z(t)$ na dokładność estymat,
  \item przydatności modelu~\eqref{eq:model} do opisu rzeczywistych sygnałów
        EKG z~bazy MIT-BIH Arrhythmia Database~\cite{mitdb, physionet}.
\end{itemize}

\subsection{Opis zastosowanej metody}

\subsubsection{Postać całkowa modelu i podział parametrów}\label{sec:postac_calkowa}
Pierwsze dwa równania układu~\eqref{eq:model} nie zależą od $z$ i~mają
rozwiązanie analityczne. Przy oznaczeniu $\omega = 2\pi f_h$ i~warunkach
początkowych $x(0)=-1$, $y(0)=0$:
\begin{equation}\label{eq:xy}
x(t) = -\cos(\omega t), \qquad y(t) = -\sin(\omega t),
\end{equation}
zatem faza cyklu
\begin{equation}\label{eq:faza}
\varphi(t) = \operatorname{atan2}\bigl(-\sin(\omega t),\,-\cos(\omega t)\bigr)
\end{equation}
jest znaną funkcją czasu zależną jedynie od $f_h$. Faza rośnie liniowo od
$-\pi$ do $\pi$ w~każdym cyklu i~w~momencie $\varphi = \pi$ wraca skokowo do
$-\pi$. Prawa strona trzeciego równania nie zależy więc od $z$, a~$z(t)$
otrzymuje się przez bezpośrednie całkowanie:
\begin{equation}\label{eq:z_calka}
z(t) = z_0 + A\,\Phi_0(t) + \sum_{i=1}^{5} a_i\,\Phi_i(t),
\end{equation}
gdzie
\begin{align}
\Phi_0(t) &= \int_0^t \sin(2\pi f_r u)\,du
           = \frac{1-\cos(2\pi f_r t)}{2\pi f_r}, \label{eq:phi0}\\
\Phi_i(t) &= -\int_0^t \xi_i(u)\,e^{-\xi_i^2(u)/2b_i^2}\,du,
  \qquad \xi_i(u) = \varphi(u) - \vartheta_i. \label{eq:phii}
\end{align}

Przebiegi bazowe $\Phi_0$ i~$\Phi_1,\dots,\Phi_5$ zależą tylko od
parametrów $f_h$, $f_r$, $b_1,\dots,b_5$, $\vartheta_1,\dots,\vartheta_5$,
natomiast $z(t)$ jest kombinacją liniową tych przebiegów ze współczynnikami
$z_0$, $A$, $a_1,\dots,a_5$. Parametry modelu dzielą się więc na dwie grupy:
\begin{itemize}
  \item 12 parametrów nieliniowych
        $\bm{q} = [f_h,\, f_r,\, b_1,\dots,b_5,\, \vartheta_1,\dots,\vartheta_5]^T$,
  \item 7 parametrów liniowych
        $\bm{c} = [z_0,\, A,\, a_1,\dots,a_5]^T$.
\end{itemize}
Dla próbek sygnału w~chwilach $t_1,\dots,t_N$ zależność~\eqref{eq:z_calka}
zapisuje się macierzowo:
\begin{equation}\label{eq:macierz}
\bm{z} = \mathbf{M}(\bm{q})\,\bm{c}, \qquad
\mathbf{M}(\bm{q}) =
\bigl[\,\bm{1}\;\; \bm{\Phi}_0\;\; \bm{\Phi}_1\;\; \cdots\;\; \bm{\Phi}_5\,\bigr]
\in \mathbb{R}^{N\times 7},
\end{equation}
gdzie kolumny macierzy $\mathbf{M}$ to wartości przebiegów bazowych
w~chwilach $t_k$. Taki zapis pozwala zastąpić numeryczne rozwiązywanie
układu~\eqref{eq:model} obliczeniem macierzy $\mathbf{M}$, a~parametry
liniowe wyznaczać metodą najmniejszych kwadratów (punkt~\ref{sec:minimalizacja}).

Całki~\eqref{eq:phii} obliczane są numerycznie metodą trapezów
(\texttt{cumtrapz}). Ponieważ załamek R jest bardzo wąski, całkowanie
prowadzone jest na siatce czterokrotnie gęstszej od siatki próbkowania,
a~wynik odczytywany jest w~chwilach $t_k$.

Gdy szerokość $b_i$ jest mała w~porównaniu z~odstępami między załamkami,
całka~\eqref{eq:phii} w~otoczeniu fazy $\vartheta_i$ ma postać
\begin{equation}\label{eq:gauss}
a_i\,\Phi_i(t) \approx \frac{a_i b_i^2}{\omega}\, e^{-\xi_i^2(t)/2b_i^2}
  + \text{const},
\end{equation}
czyli każdy załamek jest funkcją Gaussa fazy o~środku $\vartheta_i$,
odchyleniu standardowym $b_i$ i~wysokości $h_i = a_i b_i^2/\omega$.
Zależność ta jest wykorzystywana przy wyznaczaniu punktu startowego
i~w~więzach.

\subsubsection{Wyznaczanie punktu startowego}
Metoda Neldera--Meada jest metodą lokalną, dlatego punkt startowy dla
parametrów nieliniowych $\bm{q}$ wyznaczany jest bezpośrednio z~sygnału
w~następujących krokach.
\begin{enumerate}
  \item \textbf{Detekcja załamków R.} Załamki R wyznaczane są jako maksima
        lokalne sygnału (\texttt{findpeaks}) leżące powyżej
        $\min z + 0{,}6\,(\max z - \min z)$ i~oddalone od siebie o~co
        najmniej \SI{0,3}{s}. Ich położenia oznaczamy $t_{R,1}, t_{R,2},\dots$
  \item \textbf{Tętno.} $f_h = 1/\operatorname{med}_j\,(t_{R,j+1}-t_{R,j})$.
        Mediana jest odporna na pojedyncze błędne detekcje.
  \item \textbf{Częstotliwość oddechu.} $f_r$ przyjmowane jest jako
        częstotliwość największego prążka widma amplitudowego $|\mathrm{FFT}(z)|$
        w~paśmie \SIrange{0,05}{0,5}{Hz}, w~którym oddech jest jedyną
        wyraźną składową. Na danych rzeczywistych $f_r$ ustalane jest
        z~góry (punkt~\ref{sec:dane_rzeczywiste}).
  \item \textbf{Uśredniony cykl.} Z~sygnału wycinane są
        fragmenty $z(t_{R,j}+\tau)$ od $\tau = -0{,}45\,T_{RR}$
        do $\tau = 0{,}75\,T_{RR}$, gdzie $T_{RR} = 1/f_h$, obejmujące wszystkie pełne uderzenia (wartości
        między próbkami uzyskiwane są interpolacją liniową). Ich średnia
        $\bar z(\tau)$ zachowuje kształt pojedynczego uderzenia, a~szum
        i~wahania linii bazowej są w~niej silnie stłumione.
  \item \textbf{Położenia i~szerokości załamków.} Dla każdego załamka
        w~przedziale $\tau$ typowym dla niego (tab.~\ref{tab:okna})
        wyszukiwane jest najwyższe maksimum funkcji
        $\kappa_i\bigl(\bar z(\tau) - \operatorname{med}\bar z\bigr)$, gdzie
        $\kappa_i = +1$ dla P, R, T oraz $\kappa_i=-1$ dla Q, S. Jeżeli maksimum
        występuje w~$\tau_i$ i~ma szerokość połówkową $w_i$ [s], to zgodnie
        z~\eqref{eq:gauss}:
        \begin{equation}\label{eq:start_th_b}
        \vartheta_i = \varphi(t_{R,1}) + \omega\,\tau_i, \qquad
        b_i = \frac{\omega\, w_i}{2\sqrt{2\ln 2}} \approx \frac{\omega\,w_i}{2{,}355},
        \end{equation}
        przy czym $\vartheta_i$ sprowadzane jest do przedziału $[-\pi,\pi]$.
        Gdy w~przedziale brak maksimum, przyjmowany jest jego najwyższy punkt
        i~$b_i$ równe $\omega/4$ szerokości przedziału.
\end{enumerate}

\begin{table}[H]
\centering
\caption{Przedziały poszukiwania załamków względem załamka R
         (w~jednostkach $T_{RR}$).}
\label{tab:okna}
\begin{tabular}{lccccc}
\toprule
Załamek & P & Q & R & S & T \\
\midrule
$\tau/T_{RR}$ & $[-0{,}30;\,-0{,}10]$ & $[-0{,}08;\,-0{,}01]$ &
                $[-0{,}02;\,0{,}02]$  & $[0{,}01;\,0{,}14]$  &
                $[0{,}15;\,0{,}70]$ \\
\bottomrule
\end{tabular}
\end{table}

Parametry liniowe $\bm{c}$ nie wymagają punktu startowego, ponieważ są
wyznaczane w~każdej iteracji w~sposób dokładny (punkt~\ref{sec:minimalizacja}).

\subsubsection{Minimalizacja funkcji celu}\label{sec:minimalizacja}
Parametry estymowane są metodą najmniejszych kwadratów, czyli przez
minimalizację sumy kwadratów różnic między próbkami sygnału $\bm{z}$
a~modelem~\eqref{eq:macierz}:
\begin{equation}\label{eq:J_pelna}
J(\bm{q},\bm{c}) = \bigl\|\bm{z} - \mathbf{M}(\bm{q})\,\bm{c}\bigr\|_2^2 .
\end{equation}
Dla ustalonego $\bm{q}$ jest to liniowe zadanie najmniejszych kwadratów,
którego rozwiązanie
\begin{equation}\label{eq:c_mnk}
\hat{\bm{c}}(\bm{q}) = \operatorname*{arg\,min}_{\bm{c}}
  \bigl\|\bm{z} - \mathbf{M}(\bm{q})\,\bm{c}\bigr\|_2^2
\end{equation}
wyznaczane jest operatorem \texttt{M\textbackslash z} (rozkład QR).
Minimalizacja przebiega więc tylko względem 12 parametrów nieliniowych:
\begin{equation}\label{eq:J_q}
\hat{\bm{q}} = \operatorname*{arg\,min}_{\bm{q}} J\bigl(\bm{q},\hat{\bm{c}}(\bm{q})\bigr),
\end{equation}
a~estymatą parametrów liniowych jest $\hat{\bm{c}}(\hat{\bm{q}})$. Zmniejszenie
wymiaru zadania z~19 do 12 zmiennych ułatwia działanie metody
bezgradientowej. Dla parametrów niedopuszczalnych ($f_h\le 0$, $f_r\le 0$
lub $b_i\le 0$) funkcja celu przyjmuje bardzo dużą wartość.

Do minimalizacji~\eqref{eq:J_q} użyta została funkcja \texttt{fminsearch}
(metoda sympleksu Neldera--Meada). Parametry $\bm{q}$ różnią się rzędem
wielkości, a~\texttt{fminsearch} buduje początkowy sympleks, zmieniając każdą
współrzędną o~5\% jej wartości. Z~tego powodu optymalizacja prowadzona jest
względem zmiennych pomocniczych $\bm{x}\in\mathbb{R}^{12}$:
\begin{equation}\label{eq:skalowanie}
\bm{q} = \bm{q}^{(0)} + \bm{s}\odot(\bm{x} - 20), \qquad \bm{x}^{(0)} = [20,\dots,20]^T,
\end{equation}
gdzie $\bm{q}^{(0)}$ to punkt startowy, a~$\bm{s}$ to wektor typowych
zmian parametrów: $0{,}1\%$ wartości $f_h$, $10\%$ wartości $f_r$,
$20\%$ wartości $b_i$ oraz \SI{0,05}{rad} dla $\vartheta_i$. Dzięki temu
pierwszy krok wzdłuż każdej współrzędnej odpowiada jednej typowej zmianie
danego parametru. Gdy $f_r$ jest ustalone, przyjmuje się $s_2 = 0$.

Przyjęto \texttt{TolX}~$=10^{-8}$, \texttt{TolFun}~$=10^{-16}$ oraz limit
$2\cdot10^4$ iteracji i~wywołań funkcji celu. Metoda Neldera--Meada może
zatrzymać się przedwcześnie przy zdegenerowanym sympleksie, dlatego
\texttt{fminsearch} wywoływana jest trzykrotnie, za każdym razem startując
z~wyniku poprzedniego wywołania (z~nowym sympleksem).

\subsubsection{Więzy}
Na danych rzeczywistych minimalizacja bez ograniczeń może prowadzić do
rozwiązań niezgodnych z~fizjologią, np.\ zamiany ról załamków lub
kompensowania się dwóch załamków o~przeciwnych znakach. Dlatego opcjonalnie
nakładane są więzy, uwzględniane metodą funkcji kary. Z~zależności
\eqref{eq:gauss} wyznaczane są względne wysokości załamków
$\tilde h_i = a_i b_i^2 / (\omega\,\Delta z)$, gdzie
$\Delta z = \max z - \min z$, a~miarą naruszenia więzów jest
\begin{equation}\label{eq:naruszenie}
\begin{aligned}
V(\bm{q},\bm{c}) ={}& \max(0,\tilde h_2) + \max(0,-\tilde h_3) + \max(0,\tilde h_4)
  + \sum_{i=1}^{4}\max\bigl(0,\; 0{,}03 - (\vartheta_{i+1}-\vartheta_i)\bigr)\\
 &+ \sum_{i=1}^{5}\max\bigl(0,\; |\tilde h_i| - 2\bigr)
  + \frac{1}{b_{\min}}\sum_{i=1}^{5}\max\bigl(0,\; b_{\min} - b_i\bigr),
\end{aligned}
\end{equation}
gdzie $b_{\min} = \omega\,\Delta t$ odpowiada szerokości jednej próbki
($\Delta t$ -- okres próbkowania). Kolejne składniki wymuszają kolejno:
\begin{itemize}
  \item znaki załamków: Q i~S skierowane w~dół, R w~górę,
  \item kolejność załamków: $\vartheta_1<\vartheta_2<\dots<\vartheta_5$
        z~odstępem co najmniej \SI{0,03}{rad},
  \item wysokość załamka nie większą niż dwukrotny zakres sygnału,
  \item szerokość załamka nie mniejszą niż jedna próbka.
\end{itemize}
Minimalizowana jest funkcja $J + K\,V$, gdzie $K$ jest bardzo dużą stałą.
Kara rośnie proporcjonalnie do stopnia naruszenia więzów, dzięki czemu
metoda Neldera--Meada może z~obszaru niedopuszczalnego powrócić do
dopuszczalnego. Raportowana wartość $J$ końcowego rozwiązania nie zawiera
kary.

% =========================================================================
% 2. Metodyka eksperymentów  (Osoba A)
% =========================================================================
\section{Metodyka eksperymentów}
Przeprowadzone zostały trzy eksperymenty, odpowiadające celom pracy
sformułowanym w~punkcie~\ref{sec:problem}: sprawdzenie poprawności estymacji
na danych syntetycznych bez szumu, zbadanie wpływu niepewności wartości $z(t)$
na dokładność estymat oraz ocena dopasowania modelu do rzeczywistych sygnałów
EKG. Poniżej opisano wykorzystane dane, miary jakości i~przebieg każdego
z~eksperymentów.

\subsection{Dane syntetyczne}
Dane syntetyczne generowane są przez rozwiązanie układu~\eqref{eq:model} dla
parametrów podanych w~treści zadania (tab.~\ref{tab:param_testowe}). Sygnał
ma długość \SI{30}{s} i~jest próbkowany z~częstotliwością
$f_s = \SI{250}{Hz}$ ($N = 7501$ próbek).

\begin{table}[H]
\centering
\caption{Parametry modelu użyte do wygenerowania danych syntetycznych.}
\label{tab:param_testowe}
\begin{tabular}{lccccc}
\toprule
 & P ($i=1$) & Q ($i=2$) & R ($i=3$) & S ($i=4$) & T ($i=5$) \\
\midrule
$\vartheta_i$ [rad] & $-0{,}33\pi$ & $-0{,}08\pi$ & $0$ & $0{,}08\pi$ & $0{,}55\pi$ \\
$a_i$  & $0{,}01$ & $-0{,}08$ & $0{,}75$ & $-0{,}11$ & $0{,}01$ \\
$b_i$  & $0{,}25$ & $0{,}10$  & $0{,}10$ & $0{,}10$  & $0{,}40$ \\
\midrule
\multicolumn{6}{l}{$f_h = \SI{1,2}{Hz}$, \quad $f_r = \SI{0,25}{Hz}$, \quad
  $A = 5\cdot10^{-5}$, \quad $z_0 = -2\cdot10^{-4}$} \\
\bottomrule
\end{tabular}
\end{table}

Układ~\eqref{eq:model} rozwiązywany jest funkcją \texttt{ode45}
z~tolerancjami \texttt{RelTol}~$\approx 2\cdot10^{-8}$,
\texttt{AbsTol}~$\approx 2\cdot10^{-10}$ i~krokiem nie większym niż okres
próbkowania. Dane syntetyczne powstają więc inną drogą niż przebiegi bazowe
w~estymatorze (całkowanie metodą trapezów, punkt~\ref{sec:postac_calkowa}),
dzięki czemu wynik testu nie jest zawyżony przez identyczne błędy
numeryczne generatora i~estymatora.

\subsection{Dane rzeczywiste}\label{sec:dane_rzeczywiste}
Wykorzystano nagrania 100, 101, 103, 105 i~115 z~bazy MIT-BIH Arrhythmia
Database~\cite{mitdb, physionet}. Nagrania mają częstotliwość próbkowania
\SI{360}{Hz} i~zapisane są w~formacie 212 (dwa kanały, każda próbka zapisana
na 12 bitach). Wykorzystywany jest pierwszy kanał (odprowadzenie MLII),
a~wartości przeliczane są na miliwolty na podstawie wzmocnienia i~poziomu
zera podanych w~pliku nagłówkowym \texttt{.hea}.

Model~\eqref{eq:model} zakłada stałe tętno $f_h$, podczas gdy w~rzeczywistym
sygnale odstępy R--R zmieniają się od uderzenia do uderzenia. Z~tego powodu
model dopasowywany jest do krótkich fragmentów obejmujących cztery uderzenia
serca. Początek fragmentu ustawiany jest przed załamkiem R, w~odcinku między
załamkami T i~P, tak aby skok fazy~\eqref{eq:faza} z~$\pi$ do $-\pi$ nie
przecinał zespołu QRS.

Fragmenty trwają około \SI{3}{s} (np.\ od \SI{2,8}{s} do \SI{3,2}{s} dla
fragmentów o~najrówniejszym rytmie w~nagraniach 100, 101, 103 i~105), czyli
krócej niż jeden cykl oddechowy (u~dorosłego w~spoczynku 3--\SI{5}{s}). Na tak
krótkim odcinku składnik $A\,\Phi_0(t)$ przyjmuje postać powolnego dryfu linii
bazowej, a~parametrów $f_r$ i~$A$ nie da się od siebie oddzielić: ten sam
dryf można uzyskać dla wielu par $(f_r, A)$. Częstotliwość oddechu nie jest
więc w~tym przypadku identyfikowalna i~nie jest estymowana -- przyjmowana
jest typowa wartość $f_r = \SI{0,25}{Hz}$ (15 oddechów na minutę), a~estymata
$A$ opisuje jedynie dryf linii bazowej w~dopasowywanym fragmencie, a~nie
rzeczywistą amplitudę wahań oddechowych. Pozostałe 18 parametrów jest
estymowanych z~uwzględnieniem więzów.

\subsection{Miary jakości}\label{sec:miary}
Jakość dopasowania modelu do sygnału oceniana jest za pomocą pierwiastka
błędu średniokwadratowego, maksymalnego błędu punktowego oraz współczynnika
determinacji:
\begin{equation}\label{eq:miary}
\mathrm{RMSE} = \sqrt{\frac{1}{N}\sum_{k=1}^{N}\bigl(z_k - \hat z_k\bigr)^2},
\qquad
e_{\max} = \max_k \bigl|z_k - \hat z_k\bigr|,
\qquad
R^2 = 1 - \frac{\sum_{k=1}^{N}\bigl(z_k - \hat z_k\bigr)^2}
               {\sum_{k=1}^{N}\bigl(z_k - \bar z\bigr)^2},
\end{equation}
gdzie $\hat z_k$ to wartości modelu dla estymowanych parametrów, a~$\bar z$
to średnia próbek sygnału. RMSE i~$e_{\max}$ wyrażone są w~jednostkach
sygnału, natomiast $R^2$ określa, jaką część zmienności sygnału wyjaśnia model.

Na danych syntetycznych znane są prawdziwe wartości parametrów, dlatego
dokładność estymacji każdego parametru $\beta$ oceniana jest dodatkowo błędem
względnym
\begin{equation}\label{eq:blad_wzgl}
\delta_\beta = \frac{|\hat \beta - \beta|}{|\beta|}\cdot 100\%.
\end{equation}
Dla parametru $\vartheta_3 = 0$ błąd względny nie jest określony, dlatego
podawany jest błąd bezwzględny $|\hat\vartheta_3|$.

\subsection{Przebieg eksperymentów}

\subsubsection{Eksperyment 1: poprawność estymacji}
Program uruchamiany jest na sygnale syntetycznym bez szumu. Z~sygnału
wyznaczane są wszystkie 19 parametrów, łącznie z~$f_r$, a~więzy nie są
nakładane. Dla każdego parametru wyznaczany jest błąd~\eqref{eq:blad_wzgl},
a~dla zrekonstruowanego przebiegu miary~\eqref{eq:miary}.

\subsubsection{Eksperyment 2: wpływ niepewności wartości $z(t)$}
Niepewność pomiaru modelowana jest addytywnym szumem gaussowskim:
\begin{equation}\label{eq:szum}
\tilde z(t_k) = z(t_k) + \sigma\,\varepsilon_k, \qquad
\varepsilon_k \sim \mathcal{N}(0,1), \qquad
\sigma = p\,(\max z - \min z),
\end{equation}
gdzie $p$ to poziom szumu wyrażony jako ułamek zakresu sygnału. Odpowiadający
mu stosunek sygnału do szumu wynosi
\begin{equation}\label{eq:snr}
\mathrm{SNR} = 10\log_{10}\frac{\frac{1}{N}\sum_{k}(z_k-\bar z)^2}{\sigma^2}\ \ [\mathrm{dB}].
\end{equation}
Badane są poziomy szumu $p \in \douzup{lista poziomów, np.\ 1\%, 2\%, 5\%, 10\%}$.
Dla każdego poziomu estymacja powtarzana jest $L = \douzup{liczba}$ razy dla
niezależnych realizacji szumu (metoda Monte Carlo), tak jak
w~eksperymencie~1: bez więzów
i~z~estymacją wszystkich 19 parametrów. Na podstawie estymat
$\hat\beta^{(1)},\dots,\hat\beta^{(L)}$ wyznaczane są obciążenie
i~odchylenie standardowe estymaty każdego parametru:
\begin{equation}\label{eq:mc}
\overline{\Delta\beta} = \frac{1}{L}\sum_{l=1}^{L}\hat\beta^{(l)} - \beta,
\qquad
\sigma_{\hat\beta} = \sqrt{\frac{1}{L-1}\sum_{l=1}^{L}
  \Bigl(\hat\beta^{(l)} - \frac{1}{L}\sum_{m=1}^{L}\hat\beta^{(m)}\Bigr)^2}.
\end{equation}
Pozwala to wskazać parametry najbardziej i~najmniej odporne na szum.

\subsubsection{Eksperyment 3: dopasowanie do rzeczywistych sygnałów EKG}
Eksperyment przeprowadzany jest w~dwóch wariantach.
\begin{enumerate}
  \item \textbf{Fragment o~najrówniejszym rytmie.} W~pierwszych \SI{5}{min}
        nagrań 100, 101, 103 i~105 wyszukiwane są trzy kolejne odstępy R--R
        o~najmniejszym rozrzucie $\max - \min$. Fragment przycinany jest tak,
        aby zaczynał się \SI{0,22}{s} przed pierwszym z~tych załamków R,
        i~obejmuje cztery uderzenia serca. Wariant ten pokazuje, jak dobrze
        model może opisać sygnał w~warunkach najbardziej zbliżonych do jego
        założeń.
  \item \textbf{Kolejne fragmenty nagrania.} Pierwsze \SI{60}{s} każdego
        z~pięciu nagrań dzielone jest na kolejne, nienakładające się
        fragmenty po cztery uderzenia serca. Każdy fragment zaczyna się
        $0{,}35\,T_{RR}$ przed załamkiem R, gdzie $T_{RR}$ to mediana odstępów
        R--R w~nagraniu, a~model dopasowywany jest do każdego fragmentu
        niezależnie. Dla każdego fragmentu wyznaczane są miary~\eqref{eq:miary}
        oraz średnia i~odchylenie standardowe odstępów R--R, a~dla każdego
        nagrania -- średnia, mediana, minimum i~maksimum RMSE oraz $R^2$ ze
        wszystkich fragmentów. Wariant ten pokazuje, jak model sprawdza się
        na typowych, a~nie tylko wybranych fragmentach sygnału.
\end{enumerate}
Wyniki porównywane są również jakościowo, na wykresach sygnału, modelu
i~różnicy między nimi, z~uwzględnieniem zmienności rytmu serca, kształtu
załamków oraz dryfu linii bazowej.

% =========================================================================
% 3. Wyniki eksperymentów  (Osoba B)
% =========================================================================
\section{Wyniki eksperymentów}

% =========================================================================
% 4. Wnioski
% =========================================================================
\section{Wnioski}

% =========================================================================
% 5. Listing
% =========================================================================
\section{Listing}
Program napisany został w~środowisku MATLAB. Każda funkcja znajduje się w~osobnym pliku \texttt{.m}. Skrypt \texttt{main.m} przeprowadza estymację na danych syntetycznych, a~funkcja \texttt{dopasuj\_nagranie} -- na wybranym nagraniu z~bazy MIT-BIH.

\subsection{Program główny}
\begin{lstlisting}[caption={\texttt{main.m}}]
clearvars; close all; clc;

p = parametry_testowe();
fs = 250;
t = (0 : 1/fs : 30)';

rng(0);
z = dodaj_szum(generuj_ekg(p, t), 0.00);

start = punkt_startowy(t, z, []); 
wynik = dopasuj(t, z, start, [], false);

pokaz_wyniki(wynik, start, t, z, p);
rysuj_dopasowanie(t, z, wynik, 'Sygnal testowy', 'dopasowanie_testowe.png');
\end{lstlisting}

\subsection{Generowanie danych syntetycznych}
\begin{lstlisting}[caption={\texttt{parametry\_testowe.m}}]
function p = parametry_testowe()

% Przykladowe parametry modelu z tresci zadania 
% OUTPUT:
%   p - struktura z polami fh, fr, A, z0, a, b, th
%       (a, b, th to wektory 1x5 dla zalamkow P, Q, R, S, T)

p.fh = 1.2;
p.fr = 0.25;
p.A  = 5e-5;
p.z0 = -2e-4;
p.a  = [0.01, -0.08, 0.75, -0.11, 0.01];
p.b  = [0.25,  0.10, 0.10,  0.10, 0.40];
p.th = pi * [-0.33, -0.08, 0, 0.08, 0.55];

end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{model\_ekg.m}}]
function ds = model_ekg(t, s, p)
%   Składnia
%       ds = model_ekg(t, s, p)
%
%   Argumenty wejściowe
%       t - punkt czasu
%       s - pionowy wektor stanu [x; y; z]
%       p - struktura parametrów (jak w parametry_testowe)
%
%   Argumenty wyjściowe
%       ds - pionowy wektor pochodnych [dx/dt; dy/dt; dz/dt]

    w = 2*pi*p.fh;
    xi = atan2(s(2), s(1)) - p.th;

    ds = [ -w*s(2);
            w*s(1);
            p.A*sin(2*pi*p.fr*t) - sum(p.a .* xi .* exp(-xi.^2 ./ (2*p.b.^2))) ];
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{generuj\_ekg.m}}]
function z = generuj_ekg(p, t, tol)
% funkcja generuje sygnał EKG z układu (1) za pomocą ode45
% i zwraca samo z w punktach czasu t.

    if nargin < 3
        tol = 2137e-11;
    end

    opcje = odeset('RelTol', tol, 'AbsTol', tol/100, 'MaxStep', t(2) - t(1));
    [~, S] = ode45(@(tt, s) model_ekg(tt, s, p), t, [-1; 0; p.z0], opcje);
    z = S(:, 3);
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{dodaj\_szum.m}}]
function zs = dodaj_szum(z, poziom)
% funkcja dodaje do sygnału szum.
% poziom to odchylenie standardowe jako ułamek zakresu sygnału,
% np. 0.05 to 5% wysokości R

    sigma = poziom * (max(z) - min(z));
    zs = z + sigma * randn(size(z));
end
\end{lstlisting}

\subsection{Wyznaczanie punktu startowego}
\begin{lstlisting}[caption={\texttt{punkt\_startowy.m}}]
function start = punkt_startowy(t, z, fr_stale)
% funkcja szacuje z samego sygnału punkt startowy dla fminsearch
% (12 parametrów nieliniowych: fh, fr, b1..b5, th1..th5).
% fr_stale - jak fragment jest krótszy niż oddech, fr i tak się nie da
% odczytać, więc podajemy je na sztywno

    fs = 1 / (t(2) - t(1)); % częstotliwość próbkowania

    % najpierw fh, bo z niego liczymy fazę
    [start.fh, tR] = szacuj_fh(t, z, fs);

    if isempty(fr_stale)
        start.fr = szacuj_fr(z, fs);
    else
        start.fr = fr_stale;
    end

    [tau, cykl] = usredniony_cykl(t, z, tR, start.fh, fs);
    [start.th, start.b] = szacuj_zalamki(tau, cykl, tR(1), start.fh);
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{znajdz\_R.m}}]
function iR = znajdz_R(z, fs)
% funkcja szuka załamków R: najwyższe szczyty w sygnale
% (wyższe niż 60% zakresu sygnału), co najmniej 0.3 s od siebie

    prog = min(z) + 0.6*(max(z) - min(z));
    [~, iR] = findpeaks(z, 'MinPeakHeight', prog, 'MinPeakDistance', round(0.3*fs));
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{szacuj\_fh.m}}]
function [fh, tR] = szacuj_fh(t, z, fs)
% funkcja szacuje tętno fh = 1 / (typowy odstęp między załamkami R)
% zwraca też chwile załamków R

    tR = t(znajdz_R(z, fs));
    fh = 1 / median(diff(tR));
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{szacuj\_fr.m}}]
function fr = szacuj_fr(z, fs)
% funkcja szacuje częstotliwość oddechu fr jako najwyższy prążek
% widma FFT w zakresie 0.05-0.5 Hz. Bo w 0.05-0.5 Hz oddech to
% jedyny wyraźny "prążek"

    x = z(:) - mean(z);
    N = numel(x);
    F = abs(fft(x));
    f = (0:N-1)' * fs / N;

    zakres = find(f >= 0.05 & f <= 0.5); % pasmo
    [~, k] = max(F(zakres)); % najwyższy słupek w tym paśmie
    fr = f(zakres(k));
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{usredniony\_cykl.m}}]
function [tau, cykl] = usredniony_cykl(t, z, tR, fh, fs)
% funkcja nakłada wszystkie uderzenia na siebie (wycinki wokół każdego R)
% i uśrednia je. kształt zostaje, a szum się znosi.
% tau to czas względem R: od 0.45 okresu przed R do 0.75 okresu po R

    RR = 1/fh; % okres jednego uderzenia
    tau = (-0.45*RR : 1/fs : 0.75*RR)'; % okno wokół R

    % bierzemy tylko uderzenia, które mieszczą się w całości
    tR = tR(tR + tau(1) >= t(1) & tR + tau(end) <= t(end));

    % każda kolumna to jedno uderzenie
    wycinki = interp1(t, z, tau + tR');
    cykl = mean(wycinki, 2);
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{szacuj\_zalamki.m}}]
function [th, b] = szacuj_zalamki(tau, cykl, tR1, fh)
% funkcja szacuje położenia (th) i szerokości (b) załamków P, Q, R, S, T
% z uśrednionego cyklu. tR1 to chwila pierwszego R.

    w = 2*pi*fh;
    RR = 1/fh;

    % gdzie szukamy każdego załamka (w okresach względem R): P, Q, R, S, T
    okna = [-0.30 -0.10; -0.08 -0.01; -0.02 0.02; 0.01 0.14; 0.15 0.70] * RR;
    znak = [1 -1 1 -1 1]; % P, R, T to górki, Q i S to dołki
    izo = median(cykl); % linia bazowa

    th3 = angle(exp(1i*(pi + w*tR1))); % faza pierwszego R
    th = zeros(1, 5);
    b = zeros(1, 5);

    for i = 1:5
        % dołki odwracamy,
        % żeby też były górkami; wysokość liczymy od linii bazowej
        y = znak(i) * (cykl - izo);
        [pk, loc, szer] = findpeaks(y, tau, 'WidthReference', 'halfheight');

        % najwyższy szczyt w oknie danego załamka
        pk(loc < okna(i, 1) | loc > okna(i, 2)) = -Inf;
        [najwyzszy, k] = max(pk);

        if ~isinf(najwyzszy)
            th(i) = th3 + w*loc(k); % przesunięcie względem R -> faza
            b(i) = w*szer(k) / 2.355; % FWHM w sekundach -> b
        else
            % w oknie nie ma żadnego szczytu: bierzemy najwyższy punkt okna,
            % a szerokość na oko = 1/4 szerokości okna
            okno = find(tau >= okna(i, 1) & tau <= okna(i, 2));
            [~, j] = max(y(okno));
            th(i) = th3 + w*tau(okno(j));
            b(i) = w*(okna(i, 2) - okna(i, 1)) / 4;
        end
    end

    th = angle(exp(1i*th)); % do przedziału [-pi, pi]
end
\end{lstlisting}

\subsection{Model i minimalizacja}
\begin{lstlisting}[caption={\texttt{przebiegi.m}}]
function M = przebiegi(q, t)
% funkcja liczy 7 kształtów (kolumny macierzy M), które potem mnożymy
% przez z0, A, a1..a5:   M = [1, oddech, P, Q, R, S, T]
% q = 12 parametrów nieliniowych [fh, fr, b1..b5, th1..th5]

    fh = q(1); fr = q(2); b = q(3:7); th = q(8:12);

    % załamki: całka numeryczna (trapezy) na 4 razy gęstszej siatce,
    % bo R jest bardzo wąski
    tg = linspace(t(1), t(end), 4*(numel(t) - 1) + 1)';
    faza = atan2(-sin(2*pi*fh*tg), -cos(2*pi*fh*tg));
    xi = faza - th; % xi dla 5 załamków
    zalamki = cumtrapz(tg, -xi .* exp(-xi.^2 ./ (2*b.^2)));
    zalamki = zalamki(1:4:end, :); % z powrotem w chwilach t

    oddech = (1 - cos(2*pi*fr*t)) / (2*pi*fr);

    M = [ones(size(t)), oddech, zalamki];
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{funkcja\_celu.m}}]
function [J, c] = funkcja_celu(q, t, z, wiezy)
% funkcja liczy J = suma kwadratów różnic (dane - model) dla 12 parametrów
% nieliniowych q. 7 parametrów liniowych c = [z0; A; a1..a5] dobiera
% sama metodą najmniejszych kwadratów (c = M \ z).

    c = [];
    fh = q(1); fr = q(2); b = q(3:7); th = q(8:12);

    % bezsensowne parametry -> ogromny błąd, fminsearch sam ucieknie
    if fh <= 0 || fr <= 0 || any(b <= 0)
        J = 2137e9;
        return;
    end

    M = przebiegi(q, t); % 7 kształtów
    c = M \ z; % 7 najlepszych mnożników
    z_model = M * c;  % sygnał model
    J = sum((z - z_model).^2); % błąd

    if wiezy
        % kara rośnie z tym, jak bardzo więzy są złamane, a nie jest stała:
        % dzięki temu fminsearch wie, w którą stronę iść, żeby z nich wyjść
        a = c(3:7)';
        zakres = max(z) - min(z);
        h = a .* b.^2 / (2*pi*fh) / zakres; % wysokości załamków / zakres
        zle_znaki = max(0, h(2)) + max(0, -h(3)) + max(0, h(4));
        zla_kolejnosc = sum(max(0, 0.03 - diff(th)));
        za_wysokie = sum(max(0, abs(h) - 2));
        % załamek nie może być węższy niż 1 próbka
        b_min = 2*pi*fh * (t(2) - t(1));
        za_waskie = sum(max(0, b_min - b)) / b_min;
        naruszenie = zle_znaki + zla_kolejnosc + za_wysokie + za_waskie;
        if naruszenie > 0
            J = J + 2137e9 * naruszenie;
        end
    end
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{dopasuj.m}}]
function wynik = dopasuj(t, z, start, fr_stale, wiezy)
% funkcja szuka parametrów: fminsearch zmienia 12 parametrów
% nieliniowych, a 7 liniowych liczy funkcja_celu (MNK).
% fr_stale ([] albo liczba) - czy fr ma zostać na sztywno
% zwraca wynik.q (12 nieliniowych), wynik.c (7 liniowych), wynik.J

    q0 = [start.fh, start.fr, start.b, start.th];

    % o ile mniej więcej mogą się zmieniać parametry:
    % fh o 0.1%, fr o 10%, b o 20%, th o 0.05 rad
    skala = [0.001*q0(1), 0.1*q0(2), 0.2*q0(3:7), 0.05*ones(1, 5)];
    if ~isempty(fr_stale)
        skala(2) = 0;
    end

    % fminsearch szuka x, a parametry to q = q0 + skala .* (x - 20).
    % start x = 20, bo fminsearch robi pierwsze kroki o 5% x, czyli o 1,
    % więc każdy parametr rusza się na początku o jedną "skalę"
    q = @(x) q0 + skala .* (x - 20);
    J = @(x) funkcja_celu(q(x), t, z, wiezy);

    opts = optimset('MaxFunEvals', 2e4, 'MaxIter', 2e4, 'TolX', 1e-8, 'TolFun', 1e-16);

    x = 20 * ones(1, 12);
    for k = 1:3
        x = fminsearch(J, x, opts);
    end

    wynik.q = q(x);
    [wynik.J, wynik.c] = funkcja_celu(wynik.q, t, z, false);
end
\end{lstlisting}

\subsection{Dane rzeczywiste}
\begin{lstlisting}[caption={\texttt{dopasuj\_nagranie.m}}]
function wynik = dopasuj_nagranie(numer, od, dlugosc)
% funkcja bierze nagranie numer z MIT-BIH (pliki Dane/<numer>.dat i .hea)
% i dopasowuje model do jego krótkiego fragmentu.
% dopasuj_nagranie('103') - sama wybiera fragment z równym rytmem
% dopasuj_nagranie('103', 60, 4) - fragment od 60 s, długości 4 s

    if isnumeric(numer), numer = num2str(numer); end
    if nargin < 2
        [od, dlugosc] = najrowniejszy_fragment(numer);
    end

    [t, z] = wczytaj_mitdb(numer, od, dlugosc);

    [t, z] = przytnij_do_R(t, z, 0.22, 2);

    % model ma stałe tętno, więc warto widzieć, jak równe są odstępy R-R
    RR = diff(t(znajdz_R(z, 1 / (t(2) - t(1)))));
    fprintf('odstepy R-R w dopasowywanym fragmencie: %s ms\n', mat2str(round(1000*RR')));

    start = punkt_startowy(t, z, 0.25);
    wynik = dopasuj(t, z, start, 0.25, true);

    pokaz_wyniki(wynik, start, t, z);
    rysuj_dopasowanie(t, z, wynik, ['MIT-BIH ' numer], ['dopasowanie_mitdb' numer '.png']);
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{najrowniejszy\_fragment.m}}]
function [od, dlugosc] = najrowniejszy_fragment(numer, ile_RR)
% funkcja szuka w pierwszych 5 minutach nagrania fragmentu, w którym
% ile_RR kolejnych odstępów R-R jest najbardziej równych.
% model ma stałe tętno fh, więc na nierównym rytmie nie trafi we wszystkie R

    if nargin < 2, ile_RR = 3; end

    [t, z] = wczytaj_mitdb(numer, 0, 300);
    tR = t(znajdz_R(z, 1 / (t(2) - t(1))));
    RR = diff(tR);

    % dla każdego miejsca: rozrzut (max - min) ile_RR kolejnych odstępów
    rozrzut = Inf(numel(RR) - ile_RR, 1);
    for i = 2:numel(RR) - ile_RR
        okno = RR(i : i + ile_RR - 1);
        rozrzut(i) = max(okno) - min(okno);
    end
    [~, i] = min(rozrzut);

    % fragment zaczyna się trochę przed R numer i-1 (przytnij_do_R i tak
    % obetnie go do 0.22 s przed R numer i) i kończy pół cyklu po ostatnim R
    od = tR(i - 1) - 0.3;
    dlugosc = tR(i + ile_RR) + 0.5*mean(RR) - od;

    fprintf('najrowniejszy fragment: od %.1f s, R-R = %s ms\n', od, mat2str(round(1000*RR(i : i + ile_RR - 1)')));
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{wczytaj\_mitdb.m}}]
function [t, z] = wczytaj_mitdb(numer, od, dlugosc)
% funkcja czyta nagranie z bazy MIT-BIH prosto z plików z PhysioNetu:
% Dane/<numer>.hea (nagłówek) i Dane/<numer>.dat (próbki, format 212).

    if isnumeric(numer), numer = num2str(numer); end
    numer = char(numer);

    % nagłówek
    f = fopen(fullfile('Dane', [numer '.hea']));
    linie = {};
    while true
        l = fgetl(f);
        if ~ischar(l), break; end
        if ~isempty(strtrim(l)) && l(1) ~= '#', linie{end+1} = l; end
    end
    fclose(f);

    % nazwa, liczba kanałów, fs, liczba próbek
    pola = strsplit(strtrim(linie{1}));
    fs = str2double(pola{3});

    % linijka = kanał 1: plik, format, wzmocnienie, bity, zero, ...
    pola = strsplit(strtrim(linie{2}));
    wzmocnienie = sscanf(pola{3}, '%f'); 
    zero = str2double(pola{5});            
    fprintf('nagranie %s: kanal 1 = %s, fs = %g Hz\n', numer, pola{end}, fs);

    f = fopen(fullfile('Dane', [numer '.dat']));
    bajty = fread(f, [3, Inf], 'uint8');
    fclose(f);
    k1 = bajty(1, :) + 256 * bitand(bajty(2, :), 15);
    k1(k1 > 2047) = k1(k1 > 2047) - 4096;

    z = (k1' - zero) / wzmocnienie;

    i = round(od*fs) + (1 : round(dlugosc*fs))';
    z = z(i);
    t = (i - 1) / fs;
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{przytnij\_do\_R.m}}]
function [t, z] = przytnij_do_R(t, z, przed_r, od_r)
% funkcja przycina EKG tak, żeby zaczynało się przed_r sekund przed R numer od_r.

    fs = 1 / (t(2) - t(1));
    iR = znajdz_R(z, fs);
    poczatek = round((t(iR(od_r)) - t(1) - przed_r) * fs) + 1;

    z = z(poczatek:end);
    t = (0:numel(z) - 1)' / fs;
end
\end{lstlisting}

\subsection{Prezentacja wyników}
\begin{lstlisting}[caption={\texttt{pokaz\_wyniki.m}}]
function [] = pokaz_wyniki(wynik, start, t, z, prawdziwe)
% funkcja wypisuje RMSE, R^2 i tabelkę: start, wynik

    q = wynik.q;
    c = wynik.c;
    z_model = przebiegi(q, t) * c;

    rmse = sqrt(mean((z - z_model).^2));
    R2 = 1 - sum((z - z_model).^2) / sum((z - mean(z)).^2);
    fprintf('RMSE = %.3g,  R^2 = %.4f\n', rmse, R2);

    nazwy = {'fh', 'fr', 'A', 'z0', 'a1', 'a2', 'a3', 'a4', 'a5', ...
             'b1', 'b2', 'b3', 'b4', 'b5', 'th1', 'th2', 'th3', 'th4', 'th5'};
    % kolejność: fh, fr, A, z0, a, b, th
    w = [q(1), q(2), c(2), c(1), c(3:7)', q(3:7), angle(exp(1i*q(8:12)))];
    s = [start.fh, start.fr, NaN, NaN, NaN(1, 5), start.b, start.th];

    if nargin < 5
        v = NaN(1, 19);
    else
        p = prawdziwe;
        v = [p.fh, p.fr, p.A, p.z0, p.a, p.b, p.th];
    end
    blad = 100 * abs(w - v) ./ abs(v);

    fprintf('%-5s %11s %11s %11s %9s\n', 'param', 'prawdziwy', 'start', 'wynik', 'blad [%]');
    for i = 1:19
        fprintf('%-5s %11.4g %11.4g %11.4g %9.2f\n', nazwy{i}, v(i), s(i), w(i), blad(i));
    end
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{rysuj\_dopasowanie.m}}]
function [] = rysuj_dopasowanie(t, z, wynik, tytul, plik_png)
% funkcja rysuje dane z modelem (góra) i różnicę dane - model (dół),
% pierwsze 5 s. jak w różnicy jest sam szum, to model niczego nie pomija

    z_model = przebiegi(wynik.q, t) * wynik.c;

    figure;
    subplot(2, 1, 1);
    plot(t, z, '.', 'Color', [0.6 0.6 0.6]);
    hold on;
    plot(t, z_model, 'r', 'LineWidth', 1.1);
    legend('dane', 'model');
    ylabel('z');
    title(tytul);
    xlim([0, min(t(end), 5)]);
    grid on;

    subplot(2, 1, 2);
    plot(t, z - z_model, 'k');
    ylabel('dane - model');
    xlabel('t [s]');
    xlim([0, min(t(end), 5)]);
    grid on;

    print(gcf, plik_png, '-dpng', '-r130');
end
\end{lstlisting}

% =========================================================================
% Źródła  (Osoba A) - styl IEEE, numeracja w kolejności cytowania
% =========================================================================
\begin{thebibliography}{9}
\addcontentsline{toc}{section}{Źródła}

\bibitem{mcsharry2003}
P.~E. McSharry, G.~D. Clifford, L.~Tarassenko, and L.~A. Smith,
``A dynamical model for generating synthetic electrocardiogram signals,''
\emph{IEEE Transactions on Biomedical Engineering}, vol.~50, no.~3,
pp.~289--294, 2003.

\bibitem{mitdb}
G.~B. Moody and R.~G. Mark,
``The impact of the MIT-BIH Arrhythmia Database,''
\emph{IEEE Engineering in Medicine and Biology Magazine}, vol.~20, no.~3,
pp.~45--50, 2001.

\bibitem{physionet}
A.~L. Goldberger \emph{et al.},
``PhysioBank, PhysioToolkit, and PhysioNet: Components of a new research
resource for complex physiologic signals,''
\emph{Circulation}, vol.~101, no.~23, pp.~e215--e220, 2000.

\end{thebibliography}

\end{document}

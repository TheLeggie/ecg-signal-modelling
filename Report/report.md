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
\sisetup{output-decimal-marker={,}, exponent-product=\cdot}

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
QRS     & zespół załamków Q, R i~S \\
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
Badane są poziomy szumu $p \in \{2\%,\, 5\%,\, 10\%\}$.
Dla każdego poziomu estymacja powtarzana jest $L = 20$ razy dla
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
Bez więzów część realizacji może zakończyć się rozwiązaniem, w~którym
załamki zamieniają się rolami albo szerokość któregoś z~nich spada prawie do
zera. Takie rozwiązania zawyżałyby średnią i~odchylenie standardowe o~wiele
rzędów wielkości, dlatego realizacja uznawana jest za poprawną, gdy każde
z~$a_i$ i~$b_i$ różni się od wartości prawdziwej o~nie więcej niż 50\%,
a~każde $\vartheta_i$ o~nie więcej niż \SI{0,1}{rad}. Sumy
w~\eqref{eq:mc} obejmują wtedy tylko poprawne realizacje, a~dla każdego
parametru podawana jest dodatkowo liczba realizacji, w~których przekroczył
ten próg. Pozwala to wskazać parametry najbardziej i~najmniej odporne na szum.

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

\subsection{Eksperyment 1: poprawność estymacji}
Na sygnale syntetycznym bez szumu program odtworzył wszystkie 19 parametrów
(tab.~\ref{tab:eksp1}). Największy błąd względny, $0{,}17\%$, mają amplitudy
$a_2$ i~$a_4$ małych załamków Q i~S, a~błąd bezwzględny $\hat\vartheta_3$
wynosi \SI{7,6e-7}{rad}. Punkt startowy był najdalej od wartości prawdziwych
dla szerokości $b_2$ i~$b_4$ (o~około 30\% za małe) oraz dla $f_r$
(o~około 7\% za duże), a~mimo to metoda Neldera--Meada doprowadziła je do
wartości prawdziwych.

\begin{table}[H]
\centering
\caption{Parametry prawdziwe, punkt startowy i~estymaty dla sygnału
         syntetycznego bez szumu. Parametry liniowe nie mają punktu startowego,
         a~dla $\vartheta_3 = 0$ błąd względny nie jest określony.}
\label{tab:eksp1}
\begin{tabular}{lrrrr}
\toprule
Parametr & Wartość prawdziwa & Punkt startowy & Estymata & $\delta_\beta$ [\%] \\
\midrule
$f_h$ [Hz]  & $1{,}200$  & $1{,}202$  & $1{,}200$  & $0{,}00$ \\
$f_r$ [Hz]  & $0{,}2500$ & $0{,}2666$ & $0{,}2500$ & $0{,}00$ \\
$A$         & $5{,}000\cdot10^{-5}$  & --        & $5{,}000\cdot10^{-5}$  & $0{,}00$ \\
$z_0$       & $-2{,}000\cdot10^{-4}$ & --        & $-2{,}000\cdot10^{-4}$ & $0{,}01$ \\
$a_1$       & $0{,}01000$  & --  & $0{,}009996$ & $0{,}04$ \\
$a_2$       & $-0{,}08000$ & --  & $-0{,}08013$ & $0{,}17$ \\
$a_3$       & $0{,}7500$   & --  & $0{,}7511$   & $0{,}15$ \\
$a_4$       & $-0{,}1100$  & --  & $-0{,}1102$  & $0{,}17$ \\
$a_5$       & $0{,}01000$  & --  & $0{,}009985$ & $0{,}15$ \\
$b_1$ [rad] & $0{,}2500$ & $0{,}2394$  & $0{,}2501$  & $0{,}04$ \\
$b_2$ [rad] & $0{,}1000$ & $0{,}06554$ & $0{,}09992$ & $0{,}08$ \\
$b_3$ [rad] & $0{,}1000$ & $0{,}09515$ & $0{,}09995$ & $0{,}05$ \\
$b_4$ [rad] & $0{,}1000$ & $0{,}06937$ & $0{,}09992$ & $0{,}08$ \\
$b_5$ [rad] & $0{,}4000$ & $0{,}3944$  & $0{,}4003$  & $0{,}07$ \\
$\vartheta_1$ [rad] & $-1{,}037$  & $-1{,}045$  & $-1{,}037$  & $0{,}00$ \\
$\vartheta_2$ [rad] & $-0{,}2513$ & $-0{,}2900$ & $-0{,}2514$ & $0{,}01$ \\
$\vartheta_3$ [rad] & $0$         & $0{,}01208$ & $-7{,}555\cdot10^{-7}$ & -- \\
$\vartheta_4$ [rad] & $0{,}2513$  & $0{,}2840$  & $0{,}2513$  & $0{,}01$ \\
$\vartheta_5$ [rad] & $1{,}728$   & $1{,}734$   & $1{,}728$   & $0{,}00$ \\
\bottomrule
\end{tabular}
\end{table}

Dla odtworzonego przebiegu $\mathrm{RMSE} = \SI{4,2e-8}{mV}$,
$e_{\max} = \SI{1,4e-7}{mV}$ i~$R^2 > 0{,}9999$, czyli RMSE to około
$0{,}004\%$ zakresu sygnału. Na rys.~\ref{rys:eksp1} przebieg modelu
pokrywa się z~danymi, a~różnica między nimi ma ten sam kształt w~każdym
uderzeniu serca. Nie jest to więc niedopasowanie modelu, tylko różnica
numeryczna między funkcją \texttt{ode45}, którą wygenerowano dane,
a~całkowaniem metodą trapezów w~estymatorze.

\begin{figure}[H]
\centering
\includegraphics[width=0.9\textwidth]{rysunki/dopasowanie_testowe.png}
\caption{Sygnał syntetyczny bez szumu i~model dla estymowanych parametrów
         (u~góry) oraz różnica między nimi (u~dołu); pierwsze \SI{5}{s}
         sygnału.}
\label{rys:eksp1}
\end{figure}

\subsection{Eksperyment 2: wpływ niepewności wartości $z(t)$}
Już przy najmniejszym szumie część realizacji kończy się błędnym rozwiązaniem
(tab.~\ref{tab:szum_ogolne}). Dla $p = 2\%$ poprawnych jest 11 z~20
realizacji, dla $p = 5\%$ -- 8, a~dla $p = 10\%$ już tylko 2.

\begin{table}[H]
\centering
\caption{Stosunek sygnału do szumu i~liczba poprawnych oraz błędnych
         realizacji ($L = 20$) dla każdego poziomu szumu. Ostatnia kolumna
         podaje, ile błędnych realizacji łamie co najmniej jeden z~więzów
         dotyczących znaków, kolejności lub szerokości załamków
         (wzór~\eqref{eq:naruszenie}).}
\label{tab:szum_ogolne}
\begin{tabular}{rrrrr}
\toprule
$p$ & SNR [dB] & Poprawne & Błędne & Błędne łamiące więzy \\
\midrule
$2\%$  & $16{,}9$ & 11 & 9  & 8  \\
$5\%$  & $8{,}9$  & 8  & 12 & 12 \\
$10\%$ & $2{,}9$  & 2  & 18 & 17 \\
\bottomrule
\end{tabular}
\end{table}

Błędne realizacje są trzech rodzajów:
\begin{itemize}
  \item szerokość załamka spada prawie do zera, a~jego amplituda rośnie bez
        ograniczeń, np.\ dla $p = 2\%$ uzyskano $b_2 = 1{,}6\cdot10^{-8}$
        i~$a_2 = 1{,}9\cdot10^{6}$,
  \item załamki zamieniają się miejscami, np.\ dla $p = 2\%$ uzyskano
        $a_3 = -0{,}111$ w~fazie \SI{0,249}{rad}, czyli w~miejscu S,
        oraz $a_4 = 0{,}743$ w~fazie bliskiej zeru, czyli w~miejscu R,
  \item dwa załamki zlewają się w~jeden, np.\ dla $p = 10\%$ uzyskano Q i~R
        w~tej samej fazie z~amplitudami $a_2 = -1440$ i~$a_3 = 1440$, które
        prawie się znoszą.
\end{itemize}
Prawie wszystkie błędne realizacje (37 z~39) łamią więzy z~eksperymentu~3.

Rys.~\ref{rys:szum5} pokazuje jedną z~błędnych realizacji dla $p = 5\%$.
Model pokrywa się z~danymi, a~różnica wygląda jak sam szum, mimo że
załamek Q przesunął się prawie do fazy załamka R
($\hat\vartheta_2 = \SI{0,008}{rad}$ zamiast \SI{-0,251}{rad}),
a~amplituda załamka S spadła do $-0{,}0015$ zamiast $-0{,}11$. Dobre
dopasowanie przebiegu nie oznacza więc poprawnych parametrów: różne zestawy
parametrów Q, R i~S dają prawie taki sam kształt zespołu QRS.

\begin{figure}[H]
\centering
\includegraphics[width=0.9\textwidth]{rysunki/dopasowanie_szum_5.png}
\caption{Sygnał syntetyczny z~szumem $p = 5\%$ i~model dla parametrów
         estymowanych w~pierwszej realizacji (u~góry) oraz różnica między
         nimi (u~dołu); pierwsze \SI{5}{s} sygnału. Ta realizacja jest
         błędna -- parametry załamków Q i~S są dalekie od prawdziwych.}
\label{rys:szum5}
\end{figure}

W~tab.~\ref{tab:szum_zle} zebrano, jak często psuje się każdy parametr
załamków. Najczęściej psują się parametry załamków Q i~S, a~przy
$p = 10\%$ także P. Faza $\vartheta_3$ załamka R psuje się co najwyżej raz,
a~jego amplituda $a_3$ -- głównie wtedy, gdy R zlewa się z~Q lub S.
Parametry załamka T psują się najwyżej raz, a~$f_h$, $f_r$, $A$ i~$z_0$ nie
popsuły się w~żadnej realizacji.

\begin{table}[H]
\centering
\caption{Liczba realizacji (z~20), w~których błąd parametru przekroczył próg
         poprawności (50\% dla $a_i$ i~$b_i$, \SI{0,1}{rad} dla
         $\vartheta_i$), dla poziomów szumu $p = 2\%$, $5\%$ i~$10\%$.}
\label{tab:szum_zle}
\begin{tabular}{lccccccccc}
\toprule
 & \multicolumn{3}{c}{$a_i$} & \multicolumn{3}{c}{$b_i$} & \multicolumn{3}{c}{$\vartheta_i$} \\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}\cmidrule(lr){8-10}
Załamek & 2\% & 5\% & 10\% & 2\% & 5\% & 10\% & 2\% & 5\% & 10\% \\
\midrule
P ($i=1$) & 2 & 6  & 13 & 1 & 5 & 10 & 2 & 5  & 11 \\
Q ($i=2$) & 5 & 10 & 14 & 5 & 7 & 9  & 7 & 10 & 11 \\
R ($i=3$) & 3 & 3  & 8  & 1 & 1 & 2  & 1 & 1  & 0  \\
S ($i=4$) & 5 & 9  & 13 & 4 & 8 & 5  & 6 & 7  & 9  \\
T ($i=5$) & 0 & 1  & 0  & 0 & 0 & 0  & 0 & 0  & 0  \\
\bottomrule
\end{tabular}
\end{table}

Dokładność estymat w~poprawnych realizacjach podano w~tab.~\ref{tab:szum_dokl}.
Błędy rosną razem z~poziomem szumu. Najdokładniej estymowane są $f_h$
(błąd poniżej $0{,}001\%$), $f_r$, $\vartheta_5$ i~$\vartheta_1$, a~także
$b_5$, $z_0$ i~$A$. Najmniej dokładne są amplitudy $a_2$ i~$a_4$ załamków
Q i~S: dla $p = 5\%$ ich obciążenie przekracza 11\%, a~odchylenie
standardowe 17\% wartości prawdziwej. Dla $\vartheta_3$ obciążenie nie
przekracza co do modułu \SI{8,8e-4}{rad}, a~odchylenie standardowe
\SI{2,0e-3}{rad}. Dla $p = 10\%$ statystyki pochodzą tylko z~dwóch
realizacji, więc są mało wiarygodne (np.\ odchylenie standardowe $b_4$ wyszło
mniejsze niż dla $p = 5\%$).

\begin{table}[H]
\centering
\caption{Błąd względny średniej estymaty $\delta_\beta$ i~odchylenie
         standardowe estymaty odniesione do wartości prawdziwej
         $\sigma_{\hat\beta}/|\beta|$, wyznaczone z~poprawnych realizacji
         (11, 8 i~2 realizacje dla $p = 2\%$, $5\%$ i~$10\%$). Wartość
         $0{,}00$ oznacza mniej niż $0{,}005\%$. Parametr
         $\vartheta_3 = 0$ omówiono w~tekście.}
\label{tab:szum_dokl}
\begin{tabular}{lrrrrrr}
\toprule
 & \multicolumn{3}{c}{$\delta_\beta$ [\%]} & \multicolumn{3}{c}{$\sigma_{\hat\beta}/|\beta|$ [\%]} \\
\cmidrule(lr){2-4}\cmidrule(lr){5-7}
Parametr & 2\% & 5\% & 10\% & 2\% & 5\% & 10\% \\
\midrule
$f_h$ & $0{,}00$ & $0{,}00$ & $0{,}00$ & $0{,}00$ & $0{,}00$ & $0{,}00$ \\
$f_r$ & $0{,}01$ & $0{,}08$ & $0{,}15$ & $0{,}05$ & $0{,}10$ & $0{,}57$ \\
$A$   & $0{,}59$ & $0{,}80$ & $2{,}08$ & $1{,}24$ & $3{,}57$ & $1{,}95$ \\
$z_0$ & $0{,}18$ & $0{,}31$ & $0{,}51$ & $0{,}26$ & $0{,}75$ & $2{,}84$ \\
$a_1$ & $0{,}20$ & $1{,}14$ & $4{,}87$ & $5{,}76$ & $6{,}93$ & $23{,}78$ \\
$a_2$ & $0{,}86$ & $12{,}16$ & $17{,}62$ & $11{,}83$ & $17{,}37$ & $27{,}86$ \\
$a_3$ & $0{,}07$ & $2{,}64$ & $9{,}43$ & $2{,}40$ & $5{,}59$ & $4{,}51$ \\
$a_4$ & $0{,}03$ & $11{,}68$ & $19{,}27$ & $10{,}56$ & $18{,}75$ & $12{,}23$ \\
$a_5$ & $0{,}48$ & $0{,}61$ & $5{,}43$ & $0{,}75$ & $2{,}03$ & $10{,}60$ \\
$b_1$ & $0{,}12$ & $0{,}95$ & $1{,}67$ & $2{,}24$ & $3{,}03$ & $14{,}66$ \\
$b_2$ & $2{,}34$ & $0{,}94$ & $6{,}62$ & $12{,}56$ & $17{,}29$ & $2{,}69$ \\
$b_3$ & $0{,}52$ & $0{,}43$ & $4{,}28$ & $2{,}30$ & $4{,}26$ & $2{,}13$ \\
$b_4$ & $1{,}48$ & $3{,}56$ & $10{,}19$ & $7{,}51$ & $10{,}01$ & $0{,}94$ \\
$b_5$ & $0{,}24$ & $0{,}08$ & $1{,}63$ & $0{,}27$ & $0{,}75$ & $3{,}44$ \\
$\vartheta_1$ & $0{,}07$ & $0{,}60$ & $1{,}81$ & $0{,}32$ & $0{,}65$ & $3{,}11$ \\
$\vartheta_2$ & $2{,}45$ & $1{,}87$ & $10{,}38$ & $9{,}85$ & $15{,}04$ & $9{,}94$ \\
$\vartheta_4$ & $1{,}28$ & $0{,}10$ & $3{,}89$ & $5{,}41$ & $6{,}17$ & $0{,}14$ \\
$\vartheta_5$ & $0{,}08$ & $0{,}11$ & $0{,}28$ & $0{,}12$ & $0{,}23$ & $0{,}25$ \\
\bottomrule
\end{tabular}
\end{table}

Oba sposoby oceny wskazują te same parametry. Załamki Q i~S są małe
($|a_2|$ i~$|a_4|$ są kilka razy mniejsze od $a_3$) i~wąskie, a~do tego leżą
tuż obok dużego załamka R. Ich udział w~sygnale jest porównywalny z~szumem,
więc łatwo je pomylić z~R albo ze sobą nawzajem. Załamek T jest szeroki
($b_5 = 0{,}4$), więc opisuje go dużo próbek i~szum się uśrednia, a~$f_h$
wynika z~położenia wszystkich załamków R w~całym \SI{30}{s} sygnale.

\subsection{Eksperyment 3: dopasowanie do rzeczywistych sygnałów EKG}

\subsubsection{Fragmenty o~najrówniejszym rytmie}
Na fragmentach o~najrówniejszym rytmie model dobrze odwzorowuje sygnał:
$R^2$ wynosi od $0{,}935$ do $0{,}985$ (tab.~\ref{tab:mitdb_wariant1}).
We wszystkich czterech fragmentach odstępy R--R różnią się o~najwyżej
\SI{3}{ms}, czyli założenie stałego tętna jest prawie spełnione. Dla
nagrania 103 dwa z~trzech wywołań \texttt{fminsearch} zakończyły się po
osiągnięciu limitu $2\cdot10^4$ wywołań funkcji celu, więc uzyskany wynik może
nie być dokładnym minimum.

\begin{table}[H]
\centering
\caption{Wyniki dopasowania modelu do fragmentów o~najrówniejszym rytmie.
         Początek to chwila w~nagraniu, od której wczytano fragment (przed
         przycięciem do \SI{0,22}{s} przed załamkiem R).}
\label{tab:mitdb_wariant1}
\begin{tabular}{crcrrr}
\toprule
Nagranie & Początek [s] & Odstępy R--R [ms] & RMSE [mV] & $e_{\max}$ [mV] & $R^2$ \\
\midrule
100 & $0{,}7$   & 789, 789, 789 & $0{,}032$ & $0{,}153$ & $0{,}963$ \\
101 & $30{,}8$  & 803, 806, 803 & $0{,}066$ & $0{,}332$ & $0{,}935$ \\
103 & $191{,}7$ & 867, 867, 867 & $0{,}053$ & $0{,}182$ & $0{,}976$ \\
105 & $129{,}1$ & 731, 733, 731 & $0{,}038$ & $0{,}208$ & $0{,}985$ \\
\bottomrule
\end{tabular}
\end{table}

Dopasowanie dla nagrania 100 pokazano na rys.~\ref{rys:mitdb100}. Model
odtwarza wszystkie załamki, a~największe różnice, do \SI{0,15}{mV}, występują
przy zespole QRS. Rzeczywisty zespół QRS nie ma dokładnie kształtu sumy trzech
funkcji Gaussa, a~załamek R jest opisany tylko kilkoma próbkami. W~różnicy
widać też powolne fale o~amplitudzie około \SI{0,05}{mV} (np.\ od \SI{2}{s}
do \SI{2,5}{s}), czyli dryf linii bazowej, którego składnik $A\,\Phi_0(t)$
nie odtwarza w~całości. Asymetrycznego kształtu załamków P i~T model też nie
oddaje dokładnie.

\begin{figure}[H]
\centering
\includegraphics[width=0.9\textwidth]{rysunki/dopasowanie_mitdb100.png}
\caption{Fragment nagrania MIT-BIH 100 o~najrówniejszym rytmie i~model dla
         estymowanych parametrów (u~góry) oraz różnica między nimi (u~dołu).}
\label{rys:mitdb100}
\end{figure}

Estymowane parametry dla nagrania 100 podano w~tab.~\ref{tab:mitdb100_param}.
Faza $\hat\vartheta_3 \approx \SI{-1,38}{rad}$, a~nie $0$, ponieważ fragment
zaczyna się \SI{0,22}{s} przed załamkiem R, a~faza w~chwili $t = 0$ wynosi
$-\pi$. Amplitudy $a_2$, $a_3$ i~$a_4$ mają wartości rzędu tysięcy, ale
o~kształcie załamka decyduje jego wysokość $h_i$. Wysokości załamków P i~T
są zbliżone do tych widocznych na rys.~\ref{rys:mitdb100}, natomiast
$h_3 \approx \SI{2,0}{mV}$ jest dużo większe niż widoczny załamek R (około
\SI{1,3}{mV} ponad linią bazową). Głębokie załamki Q i~S nakładają się na R
i~częściowo go znoszą, więc parametry Q, R i~S osobno nie mają prostej
interpretacji -- sens fizjologiczny ma dopiero ich suma.

\begin{table}[H]
\centering
\caption{Estymowane parametry modelu dla fragmentu nagrania MIT-BIH 100
         ($h_i$ -- wysokość załamka wyznaczona ze wzoru $h_i = a_i b_i^2/\omega$).}
\label{tab:mitdb100_param}
\begin{tabular}{lccccc}
\toprule
 & P ($i=1$) & Q ($i=2$) & R ($i=3$) & S ($i=4$) & T ($i=5$) \\
\midrule
$\vartheta_i$ [rad] & $-2{,}651$ & $-1{,}422$ & $-1{,}380$ & $-1{,}300$ & $1{,}544$ \\
$a_i$  & $25{,}58$ & $-255{,}4$ & $2007$ & $-3160$ & $5{,}988$ \\
$b_i$ [rad] & $0{,}2246$ & $0{,}1362$ & $0{,}08920$ & $0{,}04801$ & $0{,}3569$ \\
$h_i$ [mV]  & $0{,}162$ & $-0{,}595$ & $2{,}006$ & $-0{,}915$ & $0{,}096$ \\
\midrule
\multicolumn{6}{l}{$f_h = \SI{1,267}{Hz}$, \quad $f_r = \SI{0,25}{Hz}$ (ustalone), \quad
  $A = 0{,}03508$, \quad $z_0 = \SI{-0,3755}{mV}$} \\
\bottomrule
\end{tabular}
\end{table}

\subsubsection{Kolejne fragmenty nagrań}
Pierwsze \SI{60}{s} pięciu nagrań podzielono łącznie na 92 fragmenty.
Pominięto 5 ostatnich fragmentów nagrań, w~których zmieściły się tylko dwa
lub trzy uderzenia serca, więc wyniki dotyczą 87 fragmentów
(tab.~\ref{tab:pacjenci}). Mediana $R^2$ wynosi od $0{,}458$ dla nagrania
115 do $0{,}869$ dla nagrania 105, czyli dopasowanie jest wyraźnie gorsze niż
na fragmentach o~najrówniejszym rytmie. Najlepsze fragmenty nagrań 100, 101,
103 i~105 mają jednak $R^2$ od $0{,}960$ do $0{,}969$, podobnie jak
w~tab.~\ref{tab:mitdb_wariant1}. Tylko dla nagrania 115 najlepszy fragment
ma $R^2 = 0{,}752$.

\begin{table}[H]
\centering
\caption{Średnia, mediana, minimum i~maksimum RMSE oraz $R^2$ z~kolejnych
         fragmentów pierwszych \SI{60}{s} nagrań.}
\label{tab:pacjenci}
\begin{tabular}{ccrrrrrrrr}
\toprule
 & & \multicolumn{4}{c}{RMSE [mV]} & \multicolumn{4}{c}{$R^2$} \\
\cmidrule(lr){3-6}\cmidrule(lr){7-10}
Nagranie & Fragmenty & śr. & med. & min & max & śr. & med. & min & max \\
\midrule
100 & 18 & $0{,}108$ & $0{,}109$ & $0{,}033$ & $0{,}147$ & $0{,}580$ & $0{,}606$ & $0{,}263$ & $0{,}960$ \\
101 & 17 & $0{,}114$ & $0{,}127$ & $0{,}037$ & $0{,}174$ & $0{,}665$ & $0{,}579$ & $0{,}319$ & $0{,}960$ \\
103 & 17 & $0{,}152$ & $0{,}149$ & $0{,}056$ & $0{,}254$ & $0{,}736$ & $0{,}775$ & $0{,}401$ & $0{,}969$ \\
105 & 20 & $0{,}136$ & $0{,}107$ & $0{,}055$ & $0{,}323$ & $0{,}754$ & $0{,}869$ & $0{,}044$ & $0{,}964$ \\
115 & 15 & $0{,}222$ & $0{,}222$ & $0{,}147$ & $0{,}268$ & $0{,}477$ & $0{,}458$ & $0{,}225$ & $0{,}752$ \\
\bottomrule
\end{tabular}
\end{table}

Główną przyczyną gorszego dopasowania jest zmienność rytmu serca.
Na rys.~\ref{rys:r2_rr} widać, że im bardziej różnią się odstępy R--R we
fragmencie, tym mniejsze jest $R^2$ (współczynnik korelacji wynosi
$-0{,}66$). Gdy odchylenie standardowe odstępów R--R jest mniejsze niż
\SI{5}{ms}, $R^2$ przekracza $0{,}9$, przy około \SI{20}{ms} spada do
$0{,}35$--$0{,}8$, a~dla trzech fragmentów nagrania 105 z~odchyleniem powyżej
\SI{130}{ms} nie przekracza $0{,}3$.

\begin{figure}[H]
\centering
\includegraphics[width=0.85\textwidth]{rysunki/R2_RRstd.png}
\caption{Współczynnik determinacji $R^2$ dla każdego z~87 fragmentów
         w~zależności od odchylenia standardowego odstępów R--R we fragmencie
         (oś pozioma w~skali logarytmicznej).}
\label{rys:r2_rr}
\end{figure}

Różnicę dobrze widać na dwóch przykładach. We fragmencie nagrania 103
(rys.~\ref{rys:frag_dobry}) odchylenie standardowe odstępów R--R wynosi
\SI{3,9}{ms} i~$R^2 = 0{,}969$. Model trafia we wszystkie załamki,
a~największe różnice, do \SI{0,47}{mV}, powstają na zboczach załamków R,
gdzie nawet niewielkie przesunięcie w~czasie daje duży błąd. We fragmencie
nagrania 105 (rys.~\ref{rys:frag_slaby}) drugie uderzenie pojawia się
około \SI{0,43}{s} po pierwszym, a~kolejne odstępy wynoszą około
\SI{1,00}{s} i~\SI{0,76}{s}. Przy stałym $f_h$ model nie może trafić we
wszystkie załamki R naraz, więc dopasowuje przebieg bez wyraźnych załamków
R i~$R^2$ spada do $0{,}044$.

\begin{figure}[H]
\centering
\includegraphics[width=0.9\textwidth]{rysunki/dopasowanie_mitdb103_fragment8.png}
\caption{Fragment nagrania MIT-BIH 103 od \SI{24,9}{s} o~równym rytmie
         (odchylenie standardowe odstępów R--R \SI{3,9}{ms}) i~model (u~góry)
         oraz różnica między nimi (u~dołu).}
\label{rys:frag_dobry}
\end{figure}

\begin{figure}[H]
\centering
\includegraphics[width=0.9\textwidth]{rysunki/dopasowanie_mitdb105_fragment6.png}
\caption{Fragment nagrania MIT-BIH 105 od \SI{14,8}{s} o~nierównym rytmie
         (odchylenie standardowe odstępów R--R \SI{233}{ms}) i~model (u~góry)
         oraz różnica między nimi (u~dołu).}
\label{rys:frag_slaby}
\end{figure}

% =========================================================================
% 4. Wnioski
% =========================================================================
\section{Wnioski}
Opracowana metoda poprawnie wyznacza wszystkie 19 parametrów modelu, gdy
sygnał nie jest zaszumiony -- błąd żadnego parametru nie przekracza
$0{,}2\%$. Podział na parametry liniowe i~nieliniowe razem z~punktem startowym
z~uśrednionego cyklu wystarcza, żeby metoda Neldera--Meada trafiła
w~minimum funkcji celu.

Szum przede wszystkim psuje parametry małych i~wąskich załamków Q i~S,
a~przy większym szumie także P. Tętno $f_h$, położenie załamka R,
parametry załamka T oraz $f_r$, $A$ i~$z_0$ są na szum odporne. Bez więzów
już przy $p = 2\%$ prawie połowa realizacji kończy się rozwiązaniem
niezgodnym z~fizjologią, a~przy $p = 10\%$ prawie wszystkie. Przy tym
dopasowanie przebiegu w~takich realizacjach nadal wygląda dobrze, więc
na podstawie samego RMSE czy $R^2$ nie da się stwierdzić, czy parametry są
poprawne. Prawie wszystkie błędne rozwiązania łamią więzy używane
w~eksperymencie~3, więc stosowanie więzów także dla danych syntetycznych
powinno wyraźnie zmniejszyć liczbę błędnych realizacji.

Model dobrze odwzorowuje rzeczywisty sygnał EKG o~równym rytmie
($R^2$ do $0{,}985$). Na typowych fragmentach \SI{60}{s} nagrań dopasowanie
jest jednak wyraźnie gorsze (mediany $R^2$ od $0{,}46$ do $0{,}87$),
a~głównym ograniczeniem jest założenie stałego tętna $f_h$, bo nawet
kilkudziesięciomilisekundowe zmiany odstępów R--R przesuwają wąski załamek
R względem modelu. Mniejsze znaczenie mają kształt zespołu QRS inny niż suma
funkcji Gaussa, asymetria załamków P i~T oraz dryf linii bazowej. Na
fragmentach około \SI{3}{s} nie da się też wyznaczyć $f_r$ i~$A$,
a~parametry załamków Q, R i~S osobno nie mają prostej interpretacji
fizjologicznej.

Model można by rozszerzyć o~zmienne w~czasie tętno $f_h(t)$, np.\ osobny
okres dla każdego uderzenia wyznaczony z~wykrytych załamków R. Warto też
zastosować więzy także na danych syntetycznych z~szumem i~zwiększyć limit
wywołań funkcji celu, który nie wystarczył dla nagrania 103.

% =========================================================================
% 5. Listing
% =========================================================================
\section{Listing}
Program napisany został w~środowisku MATLAB. Każda funkcja znajduje się w~osobnym pliku \texttt{.m}. Skrypt \texttt{main.m} przeprowadza estymację na danych syntetycznych, a~funkcja \texttt{dopasuj\_nagranie} -- na wybranym nagraniu z~bazy MIT-BIH. Skrypt \texttt{eksperyment\_szum.m} powtarza estymację dla zaszumionych danych syntetycznych, a~\texttt{podsumuj\_szum.m} liczy statystyki z~poprawnych realizacji. Skrypty \texttt{wykres\_R2\_RR.m} i~\texttt{wykres\_fragmenty.m} rysują wyniki dopasowania do kolejnych fragmentów nagrań na podstawie zapisanych parametrów.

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
rysuj_dopasowanie(t, z, wynik, 'Sygnał testowy', 'dopasowanie_testowe.png');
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
    emax = max(abs(z - z_model));
    R2 = 1 - sum((z - z_model).^2) / sum((z - mean(z)).^2);
    fprintf('RMSE = %.3g,  e_max = %.3g,  R^2 = %.4f\n', rmse, emax, R2);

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

    figure('Theme', 'light');
    subplot(2, 1, 1);
    plot(t, z, '.', 'Color', [0.6 0.6 0.6]);
    hold on;
    plot(t, z_model, 'r', 'LineWidth', 1.1);
    legend('dane', 'model');
    ylabel('z [mV]');
    title(tytul);
    xlim([0, min(t(end), 5)]);
    grid on;

    subplot(2, 1, 2);
    plot(t, z - z_model, 'k');
    ylabel('dane - model [mV]');
    xlabel('t [s]');
    xlim([0, min(t(end), 5)]);
    grid on;

    fontsize(gcf, 12, 'points');
    exportgraphics(gcf, plik_png, 'Resolution', 300);
end
\end{lstlisting}

\subsection{Eksperymenty}
\begin{lstlisting}[caption={\texttt{eksperyment\_szum.m}}]
clearvars; close all; clc;

p = parametry_testowe();
fs = 250;
t = (0 : 1/fs : 30)';
z = generuj_ekg(p, t);

poziomy = [0.02, 0.05, 0.10];
L = 20;
nazwy = {'fh', 'fr', 'A', 'z0', 'a1', 'a2', 'a3', 'a4', 'a5', ...
         'b1', 'b2', 'b3', 'b4', 'b5', 'th1', 'th2', 'th3', 'th4', 'th5'}';
v = [p.fh, p.fr, p.A, p.z0, p.a, p.b, p.th];

rng(0);
for j = 1:numel(poziomy)
    w = zeros(L, 19);
    for l = 1:L
        zs = dodaj_szum(z, poziomy(j));
        start = punkt_startowy(t, zs, []);
        wynik = dopasuj(t, zs, start, [], false);
        q = wynik.q;
        c = wynik.c;
        w(l, :) = [q(1), q(2), c(2), c(1), c(3:7)', q(3:7), angle(exp(1i*q(8:12)))];
        if l == 1
            rysuj_dopasowanie(t, zs, wynik, sprintf('Sygnał testowy, szum %g%%', 100*poziomy(j)), ...
                sprintf('dopasowanie_szum_%g.png', 100*poziomy(j)));
        end
    end

    sigma = poziomy(j) * (max(z) - min(z));
    SNR = 10*log10(mean((z - mean(z)).^2) / sigma^2);
    fprintf('p = %g%%, SNR = %.1f dB\n', 100*poziomy(j), SNR);

    obciazenie = mean(w) - v;
    tabela = table(nazwy, v', mean(w)', obciazenie', std(w)', 100*abs(obciazenie)'./abs(v'), ...
        'VariableNames', {'parametr', 'prawdziwy', 'srednia', 'obciazenie', 'odchylenie', 'blad_proc'});
    disp(tabela);
    writetable(tabela, sprintf('szum_%g.csv', 100*poziomy(j)));
    writetable(array2table(w, 'VariableNames', nazwy), sprintf('szum_%g_estymaty.csv', 100*poziomy(j)));
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{podsumuj\_szum.m}}]
clearvars; clc;

p = parametry_testowe();
v = [p.fh, p.fr, p.A, p.z0, p.a, p.b, p.th];
poziomy = [2, 5, 10];

for j = 1:numel(poziomy)
    d = readtable(sprintf('szum_%g_estymaty.csv', poziomy(j)));
    w = d{:, :};
    poprawne = all(abs(w(:, 5:14) - v(5:14)) <= 0.5*abs(v(5:14)), 2) & all(abs(w(:, 15:19) - v(15:19)) <= 0.1, 2);
    fprintf('p = %g%%: poprawne realizacje %d z %d\n', poziomy(j), sum(poprawne), numel(poprawne));

    w = w(poprawne, :);
    obciazenie = mean(w) - v;
    tabela = table(d.Properties.VariableNames', v', mean(w)', obciazenie', std(w)', 100*abs(obciazenie)'./abs(v'), ...
        'VariableNames', {'parametr', 'prawdziwy', 'srednia', 'obciazenie', 'odchylenie', 'blad_proc'});
    disp(tabela);
    writetable(tabela, sprintf('szum_%g_poprawne.csv', poziomy(j)));
end
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{wykres\_R2\_RR.m}}]
clearvars; close all; clc;

nagrania = {'MIT-BIH 100', 'MIT-BIH 115', 'MIT-BIH 103', 'MIT-BIH 101', 'MIT-BIH 105'};
RR_std = [];
R2 = [];

figure('Theme', 'light');
hold on;
for i = 1:5
    d = readtable(sprintf('../../results/osoba_%d/podsumowanie.csv', i));
    d = d(d.n_beats >= 4, :);
    plot(d.RR_std_ms, d.R2, 'o', 'LineWidth', 1.1);
    RR_std = [RR_std; d.RR_std_ms];
    R2 = [R2; d.R2];
end
set(gca, 'XScale', 'log');
xlim([1, 300]);
legend(nagrania, 'Location', 'southwest');
xlabel('odchylenie standardowe odstępów R-R [ms]');
ylabel('R^2');
grid on;
fontsize(gcf, 12, 'points');
exportgraphics(gcf, 'R2_RRstd.png', 'Resolution', 300);

r = corrcoef(RR_std, R2);
fprintf('liczba fragmentow: %d, wspolczynnik korelacji: %.2f\n', numel(R2), r(1, 2));
\end{lstlisting}
\begin{lstlisting}[caption={\texttt{wykres\_fragmenty.m}}]
clearvars; close all; clc;

osoby = [3, 5];
nagrania = {'103', '105'};
fragmenty = [8, 6];

for k = 1:2
    d = readtable(sprintf('../../results/osoba_%d/podsumowanie.csv', osoby(k)));
    d = d(d.fragment == fragmenty(k), :);
    [t, z] = wczytaj_mitdb(nagrania{k}, d.t_start_s, d.t_end_s - d.t_start_s);
    t = t - t(1);
    wynik.q = [d.fh, d.fr, d.b1, d.b2, d.b3, d.b4, d.b5, d.th1, d.th2, d.th3, d.th4, d.th5];
    wynik.c = [d.z0; d.A; d.a1; d.a2; d.a3; d.a4; d.a5];
    rysuj_dopasowanie(t, z, wynik, sprintf('MIT-BIH %s, fragment %d', nagrania{k}, fragmenty(k)), ...
        sprintf('dopasowanie_mitdb%s_fragment%d.png', nagrania{k}, fragmenty(k)));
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

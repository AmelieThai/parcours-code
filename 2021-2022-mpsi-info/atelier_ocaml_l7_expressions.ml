(* Lire une expression préfixe entière et l’évaluer.
   Exemple CLI : extension + 2 * 3 4
   Version base puis extension ; bibliothèque standard uniquement. *)
type expression = Entier of int | Add of expression*expression | Mul of expression*expression
let rec lire = function [] -> invalid_arg "expression incomplète" | ("+" as op)::xs | ("*" as op)::xs -> let a,xs=lire xs in let b,xs=lire xs in ((if op="+" then Add(a,b) else Mul(a,b)),xs) | x::xs -> (Entier(int_of_string x),xs)
let decoder xs = let e,reste=lire xs in if reste<>[] then invalid_arg "expression surnuméraire"; e
let rec evaluer = function Entier n -> n | Add(a,b) -> evaluer a+evaluer b | Mul(a,b) -> evaluer a*evaluer b
let rec operations = function Entier _ -> 0 | Add(a,b) | Mul(a,b) -> 1+operations a+operations b
let simplifier e = Entier(evaluer e)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (Printf.printf "%d\n" (evaluer (decoder args)))
  | "extension" :: args -> (let e=decoder args in let s=simplifier e in Printf.printf "valeur=%d avant=%d apres=%d\n" (evaluer s) (operations e) (operations s))

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

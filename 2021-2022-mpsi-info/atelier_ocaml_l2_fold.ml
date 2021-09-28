(* Accumuler une somme puis des bornes avec un pliage.
   Exemple CLI : extension 2 -3 8
   Version base puis extension ; bibliothèque standard uniquement. *)
let rec replier f acc = function [] -> acc | x::xs -> replier f (f acc x) xs
let somme xs = replier ( + ) 0 xs
let bornes = function [] -> None | x::xs -> Some (replier (fun (a,b) y -> (min a y,max b y)) (x,x) xs)
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (Printf.printf "%d\n" (somme (entiers args)))
  | "extension" :: args -> (match bornes (entiers args) with None -> print_endline "vide" | Some(a,b) -> Printf.printf "min=%d max=%d\n" a b)

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

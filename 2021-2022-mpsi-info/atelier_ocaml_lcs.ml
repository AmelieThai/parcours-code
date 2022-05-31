(* Calculer la longueur de la plus longue sous-séquence commune de chaînes ASCII.
   Exemple CLI : extension ABC ADC
   Version base puis extension ; bibliothèque standard uniquement. *)
let verifier_ascii s = String.iter (fun c -> if Char.code c > 127 then invalid_arg "chaînes ASCII requises") s
let tableau a b = verifier_ascii a; verifier_ascii b; let n=String.length a and m=String.length b in if n>2000 || m>2000 then invalid_arg "chaînes limitées à 2000 caractères"; let dp=Array.make_matrix (n+1) (m+1) 0 in for i=1 to n do for j=1 to m do dp.(i).(j)<-if a.[i-1]=b.[j-1] then dp.(i-1).(j-1)+1 else max dp.(i-1).(j) dp.(i).(j-1) done done; dp
let longueur a b=let dp=tableau a b in dp.(String.length a).(String.length b)
let reconstruire a b=let dp=tableau a b in let rec lire i j acc=if i=0 || j=0 then acc else if a.[i-1]=b.[j-1] then lire (i-1) (j-1) (a.[i-1]::acc) else if dp.(i-1).(j)>=dp.(i).(j-1) then lire (i-1) j acc else lire i (j-1) acc in String.of_seq (List.to_seq (lire (String.length a) (String.length b) []))
let entiers args = List.map int_of_string args
let texte nombres = String.concat " " (List.map string_of_int nombres)
let csv s = if s = "-" then [] else entiers (String.split_on_char ',' s)
let () =
  try
    let arguments = Array.to_list (Array.sub Sys.argv 1 (Array.length Sys.argv - 1)) in
    (match arguments with
  | "base" :: args -> (match args with [a;b] -> Printf.printf "%d\n" (longueur a b) | _ -> invalid_arg "deux chaînes requises")
  | "extension" :: args -> (match args with [a;b] -> print_endline (reconstruire a b) | _ -> invalid_arg "deux chaînes requises")

    | _ -> invalid_arg "usage : base ou extension puis arguments")
  with
  | Failure _ -> prerr_endline "Erreur : arguments numériques invalides."; exit 2
  | Invalid_argument message -> prerr_endline ("Erreur : " ^ message); exit 2

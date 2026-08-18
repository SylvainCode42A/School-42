NAME = push_swap

CC = cc
CFLAGS = -Wall -Wextra -Werror
INCLUDES = -I. -I ft_printf

SRC = main.c \
      Algos/push.c \
      Algos/reverse_rotate.c \
      Algos/rotate.c \
      Algos/swap.c \
      Modes/complex.c \
      Modes/medium.c \
      Modes/medium_ext1.c \
      Modes/medium_ext2.c \
      Modes/simple.c \
      Modes/simple_ext.c \
      Utils_fonctions/utils_fonctions_list.c \
      Utils_fonctions/utils_fonctions_modes.c \
      Utils_fonctions/utils_fonctions.c \
	  Utils_fonctions/utils_fonctions2.c \
      ft_push_swap.c \
      ft_push_swap_ext1.c \
      ft_push_swap_ext2.c

OBJ = $(SRC:.c=.o)

FT_PRINTF_DIR = ft_printf
FT_PRINTF = $(FT_PRINTF_DIR)/printf.a

all: $(NAME)

$(NAME): $(OBJ)
	make -C $(FT_PRINTF_DIR)
	$(CC) $(CFLAGS) $(OBJ) $(FT_PRINTF) -o $(NAME)

%.o: %.c
	$(CC) $(CFLAGS) $(INCLUDES) -c $< -o $@

clean:
	rm -f $(OBJ)
	make -C $(FT_PRINTF_DIR) clean

fclean: clean
	rm -f $(NAME)
	make -C $(FT_PRINTF_DIR) fclean

re: fclean all

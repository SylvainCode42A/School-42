/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   ft_sorted_list_insert.c                            :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/15 16:04:30 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/15 17:19:53 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

#include "ft_list.h"

void ft_putnbr(int n)
{
    char c;
    
    if (n >= 10)
        ft_putnbr(n / 10);
    c = (n % 10) + '0';
    write(1, &c, 1);
}

t_list *create_elem(void *data)
{
    t_list *node = malloc(sizeof(t_list));
    if (!node)
        return NULL;
    node->data = data;
    node->next = NULL;
    return node;
}

int ft_intcmp(void *a, void *b)
{
    int x = *(int *)a;
    int y = *(int *)b;

    return x - y;
}

void ft_sorted_list_insert(t_list **begin_list, void *data, int (*cmp)(void *, void *))
{
    t_list *current = *begin_list;
    t_list *prev = NULL;
    t_list *new_node = create_elem(data);
    if (!new_node)
        return ;
    while (current != NULL)
    {
        if (cmp(new_node->data, current->data) < 0)
        {
            if (prev == NULL)
            {
                new_node->next = *begin_list;
                *begin_list = new_node;
            }
            else
            {
                prev->next = new_node;
                new_node->next = current;    
            }
            return ;
        }
        prev = current;
        current = current->next;
    }
    if (prev)
        prev->next = new_node;
    else
        *begin_list = new_node;
    new_node->next = NULL;
}

int main(void)
{
    int data;
    int tab[3] = {1, 2, 3};

    data = 4;
    t_list *node1 = create_elem(&tab[0]);
    t_list *node2 = create_elem(&tab[1]);
    t_list *node3 = create_elem(&tab[2]);
    node1->next = node2;
    node2->next = node3;
    node3->next = NULL;
    ft_sorted_list_insert(&node1, &data, &ft_intcmp);
    t_list *current = node1;
    while (current != NULL)
    {
        ft_putnbr(*(int *)current->data);
        current = current->next;
    }
    write (1, "\n", 1);
    return 0;
}

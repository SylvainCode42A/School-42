/* ************************************************************************** */
/*                                                                            */
/*                                                        :::      ::::::::   */
/*   btree_create_node.c                                :+:      :+:    :+:   */
/*                                                    +:+ +:+         +:+     */
/*   By: sylvain <sylvain@student.42.fr>            +#+  +:+       +#+        */
/*                                                +#+#+#+#+#+   +#+           */
/*   Created: 2025/10/16 01:55:26 by sylvain           #+#    #+#             */
/*   Updated: 2025/10/16 02:07:02 by sylvain          ###   ########.fr       */
/*                                                                            */
/* ************************************************************************** */

t_btree *btree_create_node(void *item)
{
    t_btree *node = malloc(sizeof(t_btree));
    if (!node)
        return NULL;
    node->item = item;
    node->left = NULL;
    node->right = NULL;
    return node;    
}